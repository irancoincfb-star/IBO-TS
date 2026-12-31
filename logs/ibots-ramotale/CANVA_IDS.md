# Canva Asset IDs — Ramotale IBO-TS Slide Deck

> Last updated: 2026-12-31. Prior asset_ids (old accounts, MAHfO* series) are ALL STALE — confirmed inaccessible this session (EN-9 `MAHfOwEpTns` returned "could not be found"). Canva account was switched again since STATUS_LATEST.md (2026-12-30) was written. Do not reuse any MAHfO* id below this line.

## Current account — EN mockups re-uploaded via upload-asset-from-url (raw.githubusercontent.com URLs), 2026-12-31

| Slide | Source file | New asset_id | Uploaded | Separation job | Status |
|---|---|---|---|---|---|
| EN-1 | assets/mockups/IBO-TS_Global_Slide_1.png | MAHfR-k82wk | ✅ | — | **NOT to be layer-separated for text** — per HANDOFF.md, EN-1's baked text is OCR-broken; rebuild EN-1 with hand-authored HTML text over separated non-text layers (bg/phone/cards only) |
| EN-2 | assets/mockups/IBO-TS_Global_Slide_2.png | MAHfR6DPGrs | ✅ | pending | not started |
| EN-3 | assets/mockups/IBO-TS_Global_Slide_3.png | MAHfRxy-kZg | ✅ | pending | not started |
| EN-4 | assets/mockups/IBO-TS_Global_Slide_4.png | MAHfRzknzXE | ✅ | pending | not started |
| EN-5 | assets/mockups/IBO-TS_Global_Slide_5.png | MAHfR5eIq1c | ✅ | pending | not started |
| EN-6 | assets/mockups/IBO-TS_Global_Slide_6.png | MAHfR0561bY | ✅ | pending | not started |
| EN-7 | assets/mockups/IBO-TS_Global_Slide_7.png | MAHfRyVzLw8 | ✅ | pending | not started |
| EN-8 | assets/mockups/IBO-TS_Global_Slide_8.png | MAHfR0IO8mE | ✅ | pending | not started |
| EN-9 | assets/mockups/IBO-TS_Global_Slide_9.png | MAHfR07e_P0 | ✅ | pending | not started |

FA slides (1-9): not yet uploaded. EN must fully complete first per owner decision recorded in progress.csv.

## Lessons learned (carried forward)
- Canva per-account layer-separation quota is limited (exhausted after ~4 calls previously). Budget separation calls: do EN-2..EN-9 (8 slides) across however many sessions/accounts it takes; log each job result (job_id + asset status) to this file and to progress.csv **immediately**, not at the end.
- `upload-asset-from-url` works directly against `raw.githubusercontent.com/<owner>/<repo>/<commit-sha>/<path>` URLs — no Google Drive detour needed now that the mockups live in this repo. Current base commit used for all 9 uploads above: `ad425cac676fa8494381f5cde96dc862bd2c727a`.
- EN-1 is the one slide that must NOT simply be layer-separated as-is: its baked-in marketing text was OCR-mangled in prior Canva separations. Separate it only to recover background/phone/card art; all slide text must be authored as real HTML in `engine.html`/`ibots-01-en.html`, never OCR'd from the separated layers.
