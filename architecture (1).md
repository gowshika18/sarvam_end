# Architecture

## Flow
React (mobile web) -> FastAPI -> Sarvam APIs
                        |-> SQLite + local audio folder

Send: type or tap phrase -> translate -> show translation and back-translation -> approve -> speak in cloned voice -> share audio file.

Reply: upload family voice note -> FFmpeg -> Saaras caption -> urgency check -> suggested replies.

## Layout
    backend/app/main.py
    backend/app/routes/      voice, messages, replies, family
    backend/app/sarvam/      one module per product
    backend/app/languages.py single capability list
    backend/app/db.py
    frontend/src/            screens and components

## Sarvam products
| Product | Use | Priority |
|---|---|---|
| Content Studio (instant voice cloning) | Speak in own voice | Core |
| Mayura / Sarvam Translate | Translate messages | Core |
| Saaras | Caption replies | Core |
| Sarvam 105B | Suggest replies | Core |
| Bulbul | Default voice | Next |
| Prism | Flag urgent replies | Next |
| Document AI | Read a handwritten note aloud | Last |

Cloning: base `https://api.sarvam.ai`, header `api-subscription-key`, `POST /voices/create`, `POST /voices/clone`. Verify against current docs.

## Data (SQLite)
- voice: id, sarvam_voice_id, consent_at
- family: id, name, relationship, language
- message: id, family_id, source_text, translated_text, approved_at, audio_path
- reply: id, family_id, audio_path, transcript, urgent

## Our API
- POST /voice, DELETE /voice
- GET/POST/DELETE /family
- POST /messages/draft
- POST /messages/{id}/approve (generates audio)
- POST /replies

## Live link safety
- Demo access code, per-visitor rate limit, daily cap on Sarvam calls, text and upload size limits.
- Visitors use a sample voice whose owner agreed to public use. No uploading other people's voices in the demo.

## Four features
- Silent-to-Social: large phrase tiles and minimal taps. Claim eye or switch control only after testing it.
- Family Context Memory: only user-approved details; viewable and deletable. Add a `memory` table (id, family_id, note, approved_at).
- AI Family Assistant: create, understand, translate and reply, inside the compose and reply screens.
- Voice Personality DNA: cloned voice plus the user's own sample phrases for speaking style.
