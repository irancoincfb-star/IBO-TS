# Canva Asset IDs — Ramotale IBO-TS Slide Deck

> Last updated: 2026-12-31 (second update, same day). Prior asset_ids (old accounts, MAHfO* series) are ALL STALE — confirmed inaccessible this session (EN-9 `MAHfOwEpTns` returned "could not be found"). Canva account was switched again since STATUS_LATEST.md (2026-12-30) was written. Do not reuse any MAHfO* id below this line.

## Current account — EN mockups re-uploaded via upload-asset-from-url (raw.githubusercontent.com URLs), 2026-12-31

| Slide | Source file | New asset_id | Uploaded | Separation job | Status |
|---|---|---|---|---|---|
| EN-1 | assets/mockups/IBO-TS_Global_Slide_1.png | MAHfR-k82wk | ✅ | design DAHfR82iJgI | **✅ SEPARATED** — https://canva.link/u63nqorgxgjljge — use ONLY for background/phone/card art layers; do NOT reuse any text from this design (OCR-unreliable per HANDOFF.md) — author EN-1's text as hand-written HTML instead |
| EN-2 | assets/mockups/IBO-TS_Global_Slide_2.png | MAHfR6DPGrs | ✅ | attempted, failed | ❌ **quota_exceeded** ("User has exceeded their credit quota") on first attempt after EN-1 — i.e. this account's quota is ~1 separation/period, not ~4 like the previous account. BLOCKED — needs quota reset or a different/paid Canva account. |
| EN-3 | assets/mockups/IBO-TS_Global_Slide_3.png | MAHfRxy-kZg | ✅ | not attempted | blocked by same quota issue as EN-2 |
| EN-4 | assets/mockups/IBO-TS_Global_Slide_4.png | MAHfRzknzXE | ✅ | not attempted | blocked by same quota issue as EN-2 |
| EN-5 | assets/mockups/IBO-TS_Global_Slide_5.png | MAHfR5eIq1c | ✅ | not attempted | blocked by same quota issue as EN-2 |
| EN-6 | assets/mockups/IBO-TS_Global_Slide_6.png | MAHfR0561bY | ✅ | not attempted | blocked by same quota issue as EN-2 |
| EN-7 | assets/mockups/IBO-TS_Global_Slide_7.png | MAHfRyVzLw8 | ✅ | not attempted | blocked by same quota issue as EN-2 |
| EN-8 | assets/mockups/IBO-TS_Global_Slide_8.png | MAHfR0IO8mE | ✅ | not attempted | blocked by same quota issue as EN-2 |
| EN-9 | assets/mockups/IBO-TS_Global_Slide_9.png | MAHfR07e_P0 | ✅ | not attempted | blocked by same quota issue as EN-2 |

FA slides (1-9): not yet uploaded. EN must fully complete first per owner decision recorded in progress.csv.

## CURRENT REAL BLOCKER (2026-12-31)
Canva layer-separation credit quota on the currently-connected account is exhausted after exactly 1 call (EN-1). This is a genuine blocker per MASTER_PROMPT.md's "only ask if there's a genuine blocker" rule: no tool available in this session can top up or bypass Canva credits, and retrying immediately will fail identically. Needs one of:
1. The account's Canva credit quota to reset (daily/monthly, unknown cadence), or
2. A Canva account with available image-layer-separation credits connected instead.

All 9 EN mockups are already uploaded and have valid, non-stale asset_ids in the table above, so the moment credits are available, separation can resume immediately starting at EN-2 — no re-upload needed.

## Lessons learned (carried forward)
- Canva per-account layer-separation quota is limited and appears tighter on this account than previously (1 call, not ~4). Budget separation calls strictly; log each job result (job_id + asset status) to this file and to progress.csv **immediately**, not at the end.
- `upload-asset-from-url` works directly against `raw.githubusercontent.com/<owner>/<repo>/<commit-sha>/<path>` URLs — no Google Drive detour needed now that the mockups live in this repo. Base commit used for all 9 uploads: `ad425cac676fa8494381f5cde96dc862bd2c727a`.
- EN-1 is the one slide that must NOT simply reuse layer-separated text: its baked-in marketing text was OCR-mangled in prior Canva separations. The EN-1 separation done today (DAHfR82iJgI) is for background/phone/card art only; all slide text must be authored as real HTML in `engine.html`/`ibots-01-en.html`, never OCR'd.
