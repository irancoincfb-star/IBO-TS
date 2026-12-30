# -*- coding: utf-8 -*-
"""Pure-function tests for core.news_pipeline (no DB, network or Gemini)."""

from core import news_pipeline as np


def test_normalize_trend_maps_free_text_to_three_values():
    assert np.normalize_trend("Bullish") == "bullish"
    assert np.normalize_trend("نزولی برای صرافی‌ها / صعودی برای هکرها") == "neutral"
    assert np.normalize_trend("bearish") == "bearish"
    assert np.normalize_trend(None) == "neutral"
    assert len(np.normalize_trend("x" * 200)) <= 16


def test_normalize_pairs_accepts_slash_and_flat_forms():
    assert np.normalize_pairs("btc/usdt, ETHUSDT, junk") == "BTC/USDT,ETH/USDT"
    assert np.normalize_pairs(["SOL/USDT", "SOL/USDT"]) == "SOL/USDT"
    assert np.normalize_pairs("") == ""


def test_normalize_hashtags_dedupes_and_appends_brand_tag():
    out = np.normalize_hashtags("#Bitcoin, #bitcoin #بیت_کوین ibots")
    tags = out.split()
    assert tags[-1] == "#IBOTS"
    assert tags.count("#IBOTS") == 1
    assert len({t.lower() for t in tags}) == len(tags)


def test_tg_html_keeps_only_bold_and_italic():
    assert np.tg_html("<b>a</b><script>x</script> <i>b</i><br>c & d") == "<b>a</b>x <i>b</i>\nc &amp; d"


def test_parse_feed_rss_and_rejects_entities():
    rss = (
        b'<?xml version="1.0"?><rss><channel><item><title>Hello</title>'
        b"<link>https://example.com/a</link><description>&lt;p&gt;Body&lt;/p&gt;</description>"
        b"<pubDate>Tue, 29 Dec 2026 10:00:00 GMT</pubDate></item></channel></rss>"
    )
    items = np.parse_feed(rss, "Example")
    assert items and items[0]["link"] == "https://example.com/a" and items[0]["summary"] == "Body"
    assert np.parse_feed(b'<!DOCTYPE x [<!ENTITY a "b">]><rss/>', "Example") == []


def test_validate_generated_requires_persian_and_blocks_guarantees():
    good = {
        "title_fa": "بیت‌کوین رشد کرد",
        "title_en": "Bitcoin climbs",
        "fa": "بازار امروز سبز بود.",
        "en": "The market was green today.",
        "pairs": "BTC/USDT",
        "trend": "bullish",
    }
    out = np.validate_generated(good)
    assert out and out["trend"] == "bullish" and "financial advice" in out["body_en"]
    assert np.validate_generated({**good, "title_fa": "English only"}) is None
    assert np.validate_generated({**good, "en": "This is guaranteed profit"}) is None
