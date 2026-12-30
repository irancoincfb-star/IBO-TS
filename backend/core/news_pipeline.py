# -*- coding: utf-8 -*-
"""In-process crypto news pipeline (no Make / n8n / Apify dependency).

Runs inside the normal backend process (started from the growth-automation
loop, so it only lives where the other background loops live: IBOTS_ROLE
``all`` / ``worker``). Every cycle it:

1. pulls several free public RSS/Atom feeds,
2. drops items that were already published (dedupe on ``source_url``) or are
   too old,
3. asks Gemini (through ``core.ai_switcher``: key rotation + free-model
   fallback) for a short, ORIGINAL bilingual (fa/en) summary built only from the
   headline and the feed's own summary,
4. validates / normalises the answer (trend, pairs, hashtags, compliance),
5. stores it in ``news_articles`` (same table as ``/api/v1/news/ingest``), and
6. posts the fa + en versions to the Telegram channel, with an explicit
   "AI-assisted summary" line and a clearly labelled ad line.

Environment (all optional):
  NEWS_PIPELINE_ENABLED            default 1
  NEWS_PIPELINE_INTERVAL_SECONDS   default 3600 (minimum 900)
  NEWS_PIPELINE_STARTUP_DELAY      default 90
  NEWS_MAX_ITEMS_PER_RUN           default 2
  NEWS_MAX_AGE_HOURS               default 12
  NEWS_RSS_SOURCES                 "Name|https://feed,Name2|https://feed2"
  NEWS_TELEGRAM_ENABLED            default 1
  NEWS_TELEGRAM_CHAT_ID            default: the signals channel (TELEGRAM_CHANNEL_ID)
  Gemini keys: GEMINI_API_KEYS (comma list), GEMINI_API_KEY, GEMINI_API_KEY_2..50,
               KEY_API_GEMINI, N_KEY_API_GEMINI (1..50). Names ending in
               ``_UNVERIFIED`` are never used.
"""

from __future__ import annotations

import asyncio
import html
import logging
import os
import re
import time
import unicodedata
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from typing import Any, Dict, List, Optional

import httpx
from sqlalchemy import select

from core.telegram_editorial_pipeline import _MISLEADING_CLAIMS
from core.telegram_control_plane import redact_secrets
from core.vault.database import async_session
from core.vault.models import NewsArticle

logger = logging.getLogger(__name__)

_SITE_FA = "https://ibo-ts.ir"
_SITE_EN = "https://ibo-ts.com"

DEFAULT_SOURCES = [
    ("Cointelegraph", "https://cointelegraph.com/rss"),
    ("Decrypt", "https://decrypt.co/feed"),
    ("The Block", "https://www.theblock.co/rss.xml"),
    ("Bitcoin Magazine", "https://bitcoinmagazine.com/.rss/full/"),
    ("CryptoSlate", "https://cryptoslate.com/feed/"),
    ("CryptoNews", "https://cryptonews.com/news/feed/"),
]

_USER_AGENT = "Mozilla/5.0 (compatible; IBO-TS-NewsBot/1.0; +https://ibo-ts.com)"
_PERSIAN_RE = re.compile(r"[\u0600-\u06FF]")
_MAX_FEED_BYTES = 2_000_000
_FAILED: Dict[str, int] = {}  # link -> failed attempts (in-memory, bounded)
_SKIPPED: set = set()  # links the model marked as not crypto-market relevant

SYSTEM_PROMPT = (
    "You are the bilingual (Persian/English) news desk writer of IBO-TS, a crypto trading-signals platform. "
    "You write short, original summaries of crypto market news in a friendly, conversational tone. "
    "Use ONLY facts present in the given headline and summary; never invent numbers, quotes or events. "
    "Never promise profit, never say anything is guaranteed or risk-free. "
    "Respond with ONE JSON object only, no markdown fences."
)


def _log(msg: str, *args: Any) -> None:
    """Visible in Railway logs even when the root logger is at WARNING."""
    text = (msg % args) if args else msg
    print(f"[news] {text}", flush=True)


def _env_bool(name: str, default: bool) -> bool:
    raw = os.getenv(name)
    if raw is None or raw.strip() == "":
        return default
    return raw.strip().lower() in ("1", "true", "yes", "on")


def _env_int(name: str, default: int) -> int:
    try:
        return int(os.getenv(name, "").strip() or default)
    except ValueError:
        return default


# --------------------------------------------------------------------------- #
# Gemini keys
# --------------------------------------------------------------------------- #
def _gemini_env_keys() -> List[str]:
    names = (
        ["KEY_API_GEMINI", "GEMINI_API_KEY", "GOOGLE_API_KEY"]
        + [f"GEMINI_API_KEY_{i}" for i in range(2, 51)]
        + [f"{i}_KEY_API_GEMINI" for i in range(1, 51)]
    )
    keys: List[str] = []
    for name in names:
        value = os.getenv(name, "").strip()
        if len(value) >= 20 and value not in keys:
            keys.append(value)
    # GEMINI_API_KEYS (comma list) is already handled by the key vault itself.
    return keys


def register_gemini_keys() -> int:
    """Add numbered/legacy Gemini env keys to the shared key vault (idempotent)."""
    from core.ai_switcher.key_vault import key_vault

    added = 0
    with key_vault._lock:
        items = key_vault.data.setdefault("providers", {}).setdefault("gemini", [])
        known = {i.get("key") for i in items}
        for key in _gemini_env_keys():
            if key not in known:
                items.append(key_vault._new_key_entry(key))
                known.add(key)
                added += 1
        if added:
            key_vault._save()
    return added


def _vault_gemini_summary() -> str:
    try:
        from core.ai_switcher.key_vault import key_vault

        keys = key_vault.get_all_keys_by_provider("gemini")
        usable = sum(1 for k in keys if k.get("status") != "BURNED")
        return f"{usable}/{len(keys)} usable"
    except Exception:
        return "unknown"


# --------------------------------------------------------------------------- #
# RSS / Atom
# --------------------------------------------------------------------------- #
def _sources() -> List[tuple]:
    raw = os.getenv("NEWS_RSS_SOURCES", "").strip()
    if not raw:
        return list(DEFAULT_SOURCES)
    out = []
    for part in raw.split(","):
        if "|" in part:
            name, url = part.split("|", 1)
            if name.strip() and url.strip().startswith("http"):
                out.append((name.strip(), url.strip()))
    return out or list(DEFAULT_SOURCES)


def _clean_text(text: Optional[str], limit: int = 1200) -> str:
    text = html.unescape(re.sub(r"<[^>]+>", " ", text or ""))
    text = re.sub(r"\s+", " ", text).strip()
    return text[:limit]


def _parse_date(raw: Optional[str]) -> datetime:
    if raw:
        try:
            dt = parsedate_to_datetime(raw)
            return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
        except Exception:
            pass
        try:
            dt = datetime.fromisoformat(raw.strip().replace("Z", "+00:00"))
            return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
        except Exception:
            pass
    return datetime.now(timezone.utc)


def parse_feed(content: bytes, source_name: str) -> List[Dict[str, Any]]:
    """Parse RSS 2.0 or Atom bytes into plain dicts. Refuses XML that declares entities."""
    if len(content) > _MAX_FEED_BYTES or b"<!ENTITY" in content:
        return []
    try:
        root = ET.fromstring(content)
    except ET.ParseError:
        return []
    items: List[Dict[str, Any]] = []
    for node in root.iter():
        if node.tag.split("}")[-1] not in ("item", "entry"):
            continue
        fields: Dict[str, str] = {}
        link = ""
        for child in node:
            tag = child.tag.split("}")[-1].lower()
            if tag == "link":
                link = (child.attrib.get("href") or child.text or "").strip() or link
            elif tag in ("title", "description", "summary", "pubdate", "published", "updated"):
                fields.setdefault(tag, child.text or "")
        title = _clean_text(fields.get("title"), 300)
        if not title or not link.startswith("http"):
            continue
        items.append(
            {
                "source_name": source_name,
                "title": title,
                "summary": _clean_text(fields.get("description") or fields.get("summary")),
                "link": link[:500],
                "published": _parse_date(fields.get("pubdate") or fields.get("published") or fields.get("updated")),
            }
        )
    return items


async def _fetch_all(client: httpx.AsyncClient) -> List[Dict[str, Any]]:
    per_source: List[List[Dict[str, Any]]] = []
    for name, url in _sources():
        try:
            resp = await client.get(url, headers={"User-Agent": _USER_AGENT, "Accept": "application/rss+xml, application/xml, text/xml"})
            if resp.status_code != 200:
                _log("%s -> HTTP %s", name, resp.status_code)
                continue
            items = parse_feed(resp.content, name)
            items.sort(key=lambda i: i["published"], reverse=True)
            per_source.append(items)
        except Exception as exc:
            _log("%s fetch failed: %s", name, exc)
    # round-robin so one noisy source cannot dominate a run
    merged: List[Dict[str, Any]] = []
    depth = max((len(s) for s in per_source), default=0)
    for i in range(depth):
        for s in per_source:
            if i < len(s):
                merged.append(s[i])
    return merged


# --------------------------------------------------------------------------- #
# Normalisation helpers
# --------------------------------------------------------------------------- #
def normalize_trend(raw: Any) -> str:
    text = str(raw or "").lower()
    up = any(w in text for w in ("bull", "صعود"))
    down = any(w in text for w in ("bear", "نزول"))
    if up and not down:
        return "bullish"
    if down and not up:
        return "bearish"
    return "neutral"


_PAIR_SLASH = re.compile(r"\b([A-Z0-9]{2,10})\s*/\s*(USDT|USDC|BTC|ETH)\b")
_PAIR_FLAT = re.compile(r"\b([A-Z0-9]{2,8})USDT\b")


def normalize_pairs(raw: Any) -> str:
    if isinstance(raw, (list, tuple)):
        raw = ",".join(str(x) for x in raw)
    text = str(raw or "").upper()
    found: List[str] = []
    for base, quote in _PAIR_SLASH.findall(text):
        pair = f"{base}/{quote}"
        if pair not in found:
            found.append(pair)
    for base in _PAIR_FLAT.findall(text):
        pair = f"{base}/USDT"
        if pair not in found:
            found.append(pair)
    return ",".join(found[:8])[:200]


def normalize_hashtags(raw: Any, limit: int = 12) -> str:
    if isinstance(raw, (list, tuple)):
        raw = " ".join(str(x) for x in raw)
    tags: List[str] = []
    for token in re.split(r"[\s,،]+", str(raw or "")):
        token = token.strip().lstrip("#").replace("\u200c", "_")
        token = re.sub(r"[^\w\u0600-\u06FF]", "", token)
        if len(token) < 2:
            continue
        tag = "#" + token
        if tag.lower() not in [t.lower() for t in tags]:
            tags.append(tag)
    tags = [t for t in tags if t.lower() != "#ibots"][: limit - 1]
    tags.append("#IBOTS")
    return " ".join(tags)[:480]


def _slugify(text: str, fallback: str = "news") -> str:
    text = unicodedata.normalize("NFKD", text or "").encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return text[:80] if text else fallback


def _is_misleading(*texts: str) -> Optional[str]:
    lowered = " ".join(t.lower() for t in texts if t)
    for phrase in _MISLEADING_CLAIMS:
        if phrase.lower() in lowered:
            return phrase
    return None


def _ensure_disclaimer(text: str, lang: str) -> str:
    text = (text or "").strip()
    if lang == "fa":
        if "توصیه" not in text:
            text += "\n\nاین خبر صرفاً تحلیل خبری است، نه توصیه سرمایه‌گذاری."
    elif "financial advice" not in text.lower():
        text += "\n\nThis is market commentary, not financial advice."
    return text


# --------------------------------------------------------------------------- #
# Generation
# --------------------------------------------------------------------------- #
def _build_prompt(item: Dict[str, Any]) -> str:
    return (
        f"Source: {item['source_name']}\n"
        f"Headline (English): {item['title']}\n"
        f"Feed summary: {item['summary'] or '(none)'}\n\n"
        "Write the JSON object with exactly these keys:\n"
        "- skip: true ONLY if this is not about crypto markets/assets (then all other keys may be empty), else false.\n"
        "- title_fa: catchy Persian headline, fully Persian (only well-known asset names like Bitcoin may stay in English), under 12 words.\n"
        "- title_en: catchy English headline, under 14 words.\n"
        "- fa: 3-5 short sentences in friendly, conversational Persian explaining what happened and what it could mean for the market. "
        "A few relevant emojis are welcome. You may wrap key terms in <b>...</b>. No other HTML.\n"
        "- en: the same in casual, natural English (same rules).\n"
        "- hashtags_fa: 8-10 relevant Persian hashtags (use _ inside multi-word tags).\n"
        "- hashtags_en: 8-10 relevant English hashtags.\n"
        "- pairs: comma separated trading pairs the news truly affects, like BTC/USDT,ETH/USDT (max 8; empty if none).\n"
        "- trend: one of bullish, bearish, neutral (for those pairs).\n"
        "Do not include any advertisement in the text. Do not give price targets that are not in the source."
    )


async def _generate(item: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    from core.ai_switcher import auto_switcher
    from core.ai_switcher.auto_switcher import _extract_json_object

    result = await auto_switcher.execute_completion(
        prompt=_build_prompt(item),
        system_prompt=SYSTEM_PROMPT,
        preferred_provider="gemini",
        max_tokens=4096,
        timeout=75.0,
    )
    if not result.get("ok"):
        _log("generation failed: %s", "; ".join(result.get("errors", [])[:3]) or "no detail")
        return None
    parsed = _extract_json_object(result.get("text", ""))
    if parsed is None:
        _log("generation returned unparseable JSON (%s)", result.get("model"))
    return parsed


def validate_generated(data: Dict[str, Any]) -> Optional[Dict[str, str]]:
    """Return cleaned fields, or None when the model output is unusable."""
    get = lambda k: str(data.get(k) or "").strip()  # noqa: E731
    title_fa, title_en, body_fa, body_en = get("title_fa"), get("title_en"), get("fa"), get("en")
    if not (title_fa and title_en and body_fa and body_en):
        return None
    if not (_PERSIAN_RE.search(title_fa) and _PERSIAN_RE.search(body_fa)):
        return None
    if _PERSIAN_RE.search(body_en):
        return None
    if _is_misleading(title_fa, title_en, body_fa, body_en):
        return None
    return {
        "title_fa": redact_secrets(title_fa)[:300],
        "title_en": redact_secrets(title_en)[:300],
        "body_fa": _ensure_disclaimer(redact_secrets(body_fa), "fa"),
        "body_en": _ensure_disclaimer(redact_secrets(body_en), "en"),
        "hashtags_fa": normalize_hashtags(data.get("hashtags_fa")),
        "hashtags_en": normalize_hashtags(data.get("hashtags_en")),
        "pairs": normalize_pairs(data.get("pairs")),
        "trend": normalize_trend(data.get("trend")),
    }


# --------------------------------------------------------------------------- #
# Telegram
# --------------------------------------------------------------------------- #
def tg_html(text: str) -> str:
    """Keep only <b>/<i>; escape everything else so Telegram's HTML parser accepts it."""
    text = re.sub(r"<br\s*/?>", "\n", text or "", flags=re.I)
    out = []
    for part in re.split(r"(</?(?:b|i)>)", text):
        if re.fullmatch(r"</?(?:b|i)>", part):
            out.append(part)
        else:
            out.append(html.escape(re.sub(r"<[^>]+>", "", part), quote=False))
    return "".join(out)


def _pairs_block(pairs: str, trend: str, lang: str) -> str:
    if not pairs:
        return ""
    icon = {"bullish": "\U0001F7E2\u2B06\uFE0F", "bearish": "\U0001F534\u2B07\uFE0F"}.get(trend, "\u26AA")
    word = {
        "fa": {"bullish": "صعودی", "bearish": "نزولی", "neutral": "خنثی"},
        "en": {"bullish": "Bullish", "bearish": "Bearish", "neutral": "Neutral"},
    }[lang][trend]
    return "\n".join(f"{icon} {p} · {word}" for p in pairs.split(",") if p)


def build_telegram_messages(fields: Dict[str, str], slug: str, source_name: str) -> List[str]:
    fa = (
        f"\U0001F4F0 <b>{tg_html(fields['title_fa'])}</b>\n\n"
        f"{tg_html(fields['body_fa'])}\n\n"
        f"{_pairs_block(fields['pairs'], fields['trend'], 'fa')}\n\n"
        f"{html.escape(fields['hashtags_fa'], quote=False)}\n\n"
        f"\U0001F916 خلاصه‌نویسی با کمک هوش مصنوعی · منبع: {html.escape(source_name)}\n"
        f"\U0001F517 {_SITE_FA}/news/{slug}\n"
        f"\U0001F4E3 تبلیغ | IBOTS: ربات معامله‌گر هوشمند — {_SITE_FA}"
    )
    en = (
        f"\U0001F4F0 <b>{tg_html(fields['title_en'])}</b>\n\n"
        f"{tg_html(fields['body_en'])}\n\n"
        f"{_pairs_block(fields['pairs'], fields['trend'], 'en')}\n\n"
        f"{html.escape(fields['hashtags_en'], quote=False)}\n\n"
        f"\U0001F916 AI-assisted summary · Source: {html.escape(source_name)}\n"
        f"\U0001F517 {_SITE_EN}/news/{slug}\n"
        f"\U0001F4E3 Ad | IBOTS: smart trading signal bot — {_SITE_EN}"
    )
    return [re.sub(r"\n{3,}", "\n\n", m).strip()[:4096] for m in (fa, en)]


async def _tg_send(client: httpx.AsyncClient, token: str, chat_id: str, text: str) -> bool:
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload: Dict[str, Any] = {"chat_id": chat_id, "text": text, "parse_mode": "HTML", "disable_web_page_preview": True}
    for attempt in range(2):
        try:
            data = (await client.post(url, json=payload)).json()
        except Exception as exc:
            _log("telegram error: %s", type(exc).__name__)
            return False
        if data.get("ok"):
            return True
        code = data.get("error_code")
        if code == 429 and attempt == 0:
            await asyncio.sleep(min(int((data.get("parameters") or {}).get("retry_after", 3)), 30))
            continue
        if code == 400 and attempt == 0 and "parse" in str(data.get("description", "")).lower():
            payload.pop("parse_mode", None)
            payload["text"] = re.sub(r"<[^>]+>", "", text)
            continue
        _log("telegram failed: %s %s", code, str(data.get("description", ""))[:120])
        return False
    return False


async def _publish_telegram(client: httpx.AsyncClient, messages: List[str]) -> None:
    if not _env_bool("NEWS_TELEGRAM_ENABLED", True):
        return
    try:
        from core import telegram_notifier as tgn

        token = tgn.BOT_TOKEN or os.getenv("TOKEN_BOT_TELEGRAM", "").strip()
        chat_id = os.getenv("NEWS_TELEGRAM_CHAT_ID", "").strip() or tgn.channel_id()
        if not token or not chat_id:
            _log("telegram skipped (no bot token or channel id configured)")
            return
        if not await tgn._control_plane_allows_signal_broadcast():
            _log("telegram skipped (outbound halted by control plane)")
            return
    except Exception as exc:
        _log("telegram setup failed: %s", type(exc).__name__)
        return
    for text in messages:
        await _tg_send(client, token, chat_id, text)
        await asyncio.sleep(1.5)


# --------------------------------------------------------------------------- #
# Storage + main cycle
# --------------------------------------------------------------------------- #
async def _store(item: Dict[str, Any], fields: Dict[str, str]) -> Optional[str]:
    slug = f"{_slugify(fields['title_en'])}-{int(time.time())}"
    article = NewsArticle(
        slug=slug,
        title_fa=fields["title_fa"],
        title_en=fields["title_en"],
        body_fa=fields["body_fa"],
        body_en=fields["body_en"],
        hashtags_fa=fields["hashtags_fa"],
        hashtags_en=fields["hashtags_en"],
        pairs=fields["pairs"] or None,
        trend=fields["trend"],
        source_name=item["source_name"][:120],
        source_url=item["link"],
    )
    async with async_session() as db:
        db.add(article)
        try:
            await db.commit()
        except Exception as exc:
            await db.rollback()
            _log("store failed: %s", str(exc)[:200])
            return None
    return slug


async def run_news_pipeline_once() -> int:
    """One cycle. Returns how many articles were published."""
    added = register_gemini_keys()
    max_items = max(1, _env_int("NEWS_MAX_ITEMS_PER_RUN", 2))
    max_age = timedelta(hours=max(1, _env_int("NEWS_MAX_AGE_HOURS", 12)))
    cutoff = datetime.now(timezone.utc) - max_age
    published = 0

    async with httpx.AsyncClient(timeout=20.0, follow_redirects=True) as client:
        fetched = await _fetch_all(client)
        items = [i for i in fetched if i["published"] >= cutoff]
        if not items:
            _log("cycle: %d fetched, 0 recent enough; gemini keys %s", len(fetched), _vault_gemini_summary())
            return 0
        links = [i["link"] for i in items]
        async with async_session() as db:
            rows = await db.execute(select(NewsArticle.source_url).where(NewsArticle.source_url.in_(links)))
            seen = {r[0] for r in rows.all()}
        fresh = [i for i in items if i["link"] not in seen and i["link"] not in _SKIPPED and _FAILED.get(i["link"], 0) < 3]
        _log(
            "cycle: %d fetched, %d recent, %d new; gemini keys %s (+%d registered)",
            len(fetched), len(items), len(fresh), _vault_gemini_summary(), added,
        )

        for item in fresh:
            if published >= max_items:
                break
            data = await _generate(item)
            if data and data.get("skip") is True:
                _SKIPPED.add(item["link"])
                continue
            fields = validate_generated(data) if data else None
            if not fields:
                _FAILED[item["link"]] = _FAILED.get(item["link"], 0) + 1
                _log("rejected output for %s", item["link"][:80])
                continue
            slug = await _store(item, fields)
            if not slug:
                continue
            published += 1
            _log("published %s (%s)", slug, item["source_name"])
            await _publish_telegram(client, build_telegram_messages(fields, slug, item["source_name"]))
            await asyncio.sleep(8)

    if len(_FAILED) > 500:
        _FAILED.clear()
    if len(_SKIPPED) > 500:
        _SKIPPED.clear()
    return published


async def run_news_pipeline_loop() -> None:
    if not _env_bool("NEWS_PIPELINE_ENABLED", True):
        _log("pipeline disabled (NEWS_PIPELINE_ENABLED=0)")
        return
    interval = max(900, _env_int("NEWS_PIPELINE_INTERVAL_SECONDS", 3600))
    await asyncio.sleep(max(0, _env_int("NEWS_PIPELINE_STARTUP_DELAY", 90)))
    _log("pipeline started (every %ss)", interval)
    while True:
        try:
            await run_news_pipeline_once()
        except asyncio.CancelledError:
            raise
        except Exception as exc:
            _log("cycle error: %s: %s", type(exc).__name__, str(exc)[:200])
        await asyncio.sleep(interval)
