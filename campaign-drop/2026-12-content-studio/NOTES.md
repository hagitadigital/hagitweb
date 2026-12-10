# CONTENT-DEC26 · renders

| File | What | Length |
|---|---|---|
| `A-HAGIT-9x16.mp4` / `A-HAGIT-4x5.mp4` | Hagit on camera (CONTENT-STUDIO-hagit-v2), cut at 34.4s before the comment CTA, plus a 3s end card | 37.4s |
| `B-FILM-9x16.mp4` / `B-FILM-4x5.mp4` | Studio film highlights (hook, brand language, the week, post card, creation), silent, plus the end card | 21.8s |

- 4:5 = the 9:16 video centred on a blurred copy of itself.
- End card: `src/endcard.html` → `src/card-*.png` (offer: 5 founder spots, ₪1,990 instead of ₪2,500, first month free, 3 payments, until 31.12).
- Rebuild: `HAGIT=… FILM=… src/build.sh` (source footage is not in the repo).
- B has no sound. Add music from the Meta library when uploading, or leave it silent.
- Ad copy and Meta setup: `brandos/briefs/campaign-2026-12-content-studio/`.
