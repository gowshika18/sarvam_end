# Kural

Someone who has lost their voice types a message. Family hears it in that person's own voice, in the listener's language.
Built for the Sarvam Year-End Hackathon (theme: Call Family More).

## Read first
- `tasks.md`: what to do now
- `phasechecklist.md`: exit criteria per phase
- `architecture.md`: structure, data, API
- `changelog.md`: what has changed

## Stack
FastAPI (Python), React mobile web, SQLite, FFmpeg.

## Rules
1. Read the current docs at https://docs.sarvam.ai before writing any Sarvam call. Never guess endpoints, parameters or language codes.
2. Never commit `.env`, API keys, audio, the database or anyone's personal data.
3. The API key stays on the server.
4. Never send or speak a message until the user approves the exact text. Editing or retranslating resets approval.
5. Only the voice owner sets up their voice, with recorded consent. Deleting it must also delete it at Sarvam.
6. AI suggestions never invent family facts and never send anything by themselves.
7. One language capability list, in one file, drives the UI. A language is `experimental` until a speaker has checked translation and voice.
8. A product counts only when a real feature uses it. No token calls for points.
9. Tap targets are large; core actions need no typing where possible.

## Working style
- One task at a time. Run it, then commit. Commit at least once every day.
- After each task, update `tasks.md` and `changelog.md`.
- If something fails or the docs disagree, say so. Don't fake a result.

## Problem (theme: Call Family More)
People across India who have lost their voice (for example after throat cancer surgery, or with ALS) can struggle to stay part of family life. Typed messages lose warmth and a standard computer voice sounds like a stranger. Families speak many languages. How might they talk with anyone in their family, in that person's language, in a voice the family recognises?

Demo to show: one Tamil voice note, type once, send in Tamil to Grandma, Hindi to a cousin, English to a grandchild.
