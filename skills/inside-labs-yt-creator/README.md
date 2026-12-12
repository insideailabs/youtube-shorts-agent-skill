# Inside Labs Autonomous YouTube Creator Skill (`inside-labs-yt-creator`)

Drop-in agent skill for **Hermes Agent**, **OpenClaw**, **Claude Code**, or any `SKILL.md`-compatible autonomous AI agent.

## What It Automates End-to-End
1. **Interactive Onboarding & Brand Memory:** Saves your channel name, niche, video language, PyCaps caption style, custom `1080x1920` template URL, watermark, Gemini Studio TTS voice, and `Confirm First` / `Full Auto` preference locally.
2. **Cloud Video Rendering (Zero Local GPU Needed):** Calls Inside Labs Cloud Actors on Apify:
   - `insideai/ai-viral-shorts-auto-editor` (Viral Facts Multishot, Reaction Shorts, Hybrid Storytelling)
   - `insideai/ai-podcast-vod-clipper` (Podcast & YouTube VOD Speaker-Framed Shorts + 2-Stage Moment Picker)
   - `insideai/ai-top-compilation-maker` (Top-N Smart-Cut Compilations & Synced-Lyric Music Covers)
3. **Instant Telegram Delivery, Direct MP4 Link & Optional Multi-Platform Auto-Post:** Finished QC-checked videos + ready-to-paste titles & hashtags arrive straight in Telegram / MP4 link, with optional per-channel BYOK **Zernio** (2 free accounts) or **Tebar** cross-posting to YouTube Shorts, TikTok & Instagram Reels.
4. **Multi-Channel Anti-Duplicate Memory:** Persists every `usedSourceUrl`, `usedCreator`, and recent keyword per channel locally so your channels never repeat footage.

## Quick Setup
1. Copy this folder (`SKILL.md`, `scripts/run_inside_labs_actor.py`, and optional `BOT_PERSONA_SOUL.md`) into your agent's skills directory (e.g. `~/.hermes/skills/inside-labs-yt-creator/`).
   - *Optional (for dedicated Telegram/WhatsApp creator bots):* Copy `BOT_PERSONA_SOUL.md` as your profile's `SOUL.md` so any `"Hi"` / `"Halo"` greeting immediately launches the beginner-friendly 6-Step Setup Wizard.
2. Set your 2 required environment variables locally:
   - `APIFY_API_TOKEN` (free $5/mo starter account at https://apify.com/insideai)
   - `GEMINI_API_KEY` (get one at https://aistudio.google.com/apikey — Pay-As-You-Go ~$0.005/video recommended for daily batches)
   - Optional: `GROQ_API_KEY` (free karaoke alignment), `PEXELS_API_KEY`, `TELEGRAM_BOT_TOKEN` & `TELEGRAM_CHAT_ID`, `ZERNIO_API_KEY` or `TEBAR_API_KEY` (optional multi-platform auto-posting)
3. Start your channel wizard by saying: *"/setup"* or *"Hi, let's set up my Inside Labs YouTube creator channel"* (or simply *"Hi"* / *"Halo"* if using `BOT_PERSONA_SOUL.md`).

## Need Full YouTube Auto-Upload, Copyright Auto-Check & Unlimited Local Rendering ($0/Video)?
Check out the **Self-Hosted Unlimited Source Code License** at **https://insideai.online/agents** (or contact **@AI_1ns1de** on Telegram) — includes automated local YouTube Data API v3 uploading, 15-minute post-upload copyright claim auto-check, $0/video cloud fees, local GPU NVENC rendering, multi-channel dashboard, and custom OpenAI-compatible AI router support.
