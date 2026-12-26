# Kural (Sarvam Year-End Hackathon, Call Family More track)

## Product
For people who have lost their voice: type or tap once, and family hear it in their
own language, in a voice they recognise. Family reply by voice; the user reads captions.
Stack: React, FastAPI, SQLite, FFmpeg.

## Deadline
Final submission before 12:00 AM IST, 30 Dec 2026. Feature freeze: evening of 29 Dec.

## Build order (deploy and commit each step)
1. Voice cloning test: one reference clip -> Tamil, Hindi, English audio.
2. Type -> translate -> user approves text -> speak in cloned voice -> share.
3. Talk mode: large one-tap saved phrases, quick type-and-speak, played aloud.
4. Family reply by voice -> Saaras captions.
5. Sarvam 105B suggests short replies.
6. Bulbul default voice for people with no old recording.
7. More languages, one at a time.

## Rules
- Read https://docs.sarvam.ai/llms.txt before any Sarvam call. Never guess endpoints.
- One language list in code showing what each product supports. Show only what works.
- Mark each language "tested" (checked by a speaker) or "experimental".
- Never send a translation the user has not approved.
- Clone only the user's own voice, or with recorded consent. Offer delete voice.
- Public demo uses a teammate's consented voice, labelled as a demo.
- API keys in .env, listed in .gitignore. Never commit a key or a voice recording.
- Accessible UI: big targets, few taps, readable captions.
