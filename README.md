# YouTube Shorts & Podcast AI Agent Skill (+ Free n8n Video Bot)

[![Website](https://img.shields.io/badge/Website-insideai.online-111115?style=flat-square)](https://insideai.online/templates)
[![Live Demos](https://img.shields.io/badge/Watch-6_HD_Video_Demos-E53935?style=flat-square)](https://insideai.online/#video-showcase)
[![Apify Store](https://img.shields.io/badge/Apify-3_Live_Video_Actors-00C853?style=flat-square)](https://apify.com/insideai)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](LICENSE)

Free open-source **AI Agent Skill (`SKILL.md`)** and **n8n Video Bot template** by **[Inside Labs](https://insideai.online)** that **actually renders finished 1080×1920 MP4 vertical videos** — not text-only scripts.

Automatically source clean live-action footage (with 3-layer anti-cartoon filtering), write scripts, add voiceover, sync karaoke captions, clip long podcasts, or align chorus-synced music cover compilations — starting for **$0** using [Apify's recurring $5/month free starter credit](https://apify.com/insideai) and a free [Gemini API key](https://aistudio.google.com/apikey).

---

## Watch 6 Real Finished Videos (Zero Mockups)

Click any link below to watch real 1080×1920 vertical videos produced automatically by this workflow:

| Video Style | Live Cloud Actor | HD Demo |
|---|---|---|
| **Viral Facts & Explainers** | [#14 AI Viral Shorts Auto-Editor](https://apify.com/insideai/ai-viral-shorts-auto-editor) | [Watch 39s MP4](https://insideai.online/demos/demo_14a_viral_facts.mp4) |
| **Reaction & Commentary Shorts** | [#14 AI Viral Shorts Auto-Editor](https://apify.com/insideai/ai-viral-shorts-auto-editor) | [Watch 34s MP4](https://insideai.online/demos/demo_14b_reaction_shorts.mp4) |
| **Hybrid Storytelling (Real Voice + Narrator)** | [#14 AI Viral Shorts Auto-Editor](https://apify.com/insideai/ai-viral-shorts-auto-editor) | [Watch 2m 15s MP4](https://insideai.online/demos/demo_14c_hybrid_story.mp4) |
| **Podcast & Long-Video Highlights** | [#15 AI Podcast & VOD Clipper](https://apify.com/insideai/ai-podcast-vod-clipper) | [Watch 40s MP4](https://insideai.online/demos/demo_15_podcast_vod.mp4) |
| **Chorus-Synced Music Cover Compilations** | [#16 AI Top-N & Music Cover Maker](https://apify.com/insideai/ai-top-compilation-maker) | [Watch 60s MP4](https://insideai.online/demos/demo_16a_music_covers.mp4) |
| **Top 3 → 1 Ranked Countdowns** | [#16 AI Top-N & Music Cover Maker](https://apify.com/insideai/ai-top-compilation-maker) | [Watch 60s MP4](https://insideai.online/demos/demo_16b_top_ranked.mp4) |

---

## 1-Step Install

### Option 1 — Paste Into Claude or Hermes Chat
```text
https://github.com/insideailabs/youtube-shorts-agent-skill

Install the inside-labs-yt-creator skill and run check-env.
```

### Option 2 — Install as a Claude Code Plugin
```text
/plugin marketplace add insideailabs/youtube-shorts-agent-skill
/plugin install youtube-shorts-agent
```

### Option 3 — Manual Install (Hermes / Claude Code / OpenClaw)
```bash
git clone https://github.com/insideailabs/youtube-shorts-agent-skill.git
cp -r youtube-shorts-agent-skill/skills/inside-labs-yt-creator ~/.claude/skills/
# Or for Hermes Agent:
cp -r youtube-shorts-agent-skill/skills/inside-labs-yt-creator ~/.hermes/skills/
```

### Option 4 — Zero-Code n8n Video Bot (Cloud Free Trial or Self-Hosted)
Import [`n8n-templates/inside_labs_telegram_shorts_bot_n8n_template.json`](n8n-templates/inside_labs_telegram_shorts_bot_n8n_template.json) into n8n, paste your free Apify Token + Gemini API Key + Telegram Bot into Node 1's labeled boxes, and click **Execute Workflow**. Optional multi-platform auto-posting via **Zernio** or **Tebar** is built right in.

> Prefer 1-click `.zip` downloads? Grab the ready-to-unzip pack at **[https://insideai.online/templates](https://insideai.online/templates)**.

---

## Required Free Keys (BYOK — Stored Locally on Your Machine)
- `APIFY_API_TOKEN` — Get **$5/mo recurring free credit** (no credit card) at [apify.com/insideai](https://apify.com/insideai) (`Settings → API & Integrations`)
- `GEMINI_API_KEY` — Free key at [Google AI Studio](https://aistudio.google.com/apikey)
- Optional: `GROQ_API_KEY` (free karaoke alignment), `PEXELS_API_KEY` (free B-roll), `TELEGRAM_BOT_TOKEN` & `TELEGRAM_CHAT_ID` (instant MP4 delivery)

---

## 3 Live Cloud Video Engines Powered by This Skill
1. **[AI Viral Shorts & Niche Video Auto-Editor (#14)](https://apify.com/insideai/ai-viral-shorts-auto-editor)** — Viral Facts, Reaction Shorts & Hybrid Storytelling (`From $0.35 / video`)
2. **[AI Podcast & YouTube Long-Video Clipper (#15)](https://apify.com/insideai/ai-podcast-vod-clipper)** — Speaker-framed podcast highlights with complete sentence endings (`$0.65 / clip`)
3. **[AI Top-N Countdown & Music Cover Compilation Maker (#16)](https://apify.com/insideai/ai-top-compilation-maker)** — Chorus-synced covers & progressive Top 3→1 countdowns (`From $0.45 / video`)

---

## Want Unlimited $0/Video Rendering on Your Own PC?
Once you're publishing daily across multiple channels and want unlimited local rendering + direct scheduled YouTube uploads + copyright checks, explore our **Self-Hosted Video Studio** at **[https://insideai.online/agents](https://insideai.online/agents)**.

## More from Inside Labs
- **Looking for B2B Lead Gen & Email Finders?** Check out our sister open-source repo: **[`insideailabs/b2b-lead-finder-mcp-skill`](https://github.com/insideailabs/b2b-lead-finder-mcp-skill)** (13 no-login Apify lead tools + official MCP config + free n8n templates).
- **Live Proof (3 Autonomous YouTube Channels):** [https://insideai.online/portfolio](https://insideai.online/portfolio)
- **Video Tutorials & Telegram Community:** [https://insideai.online/tutorials](https://insideai.online/tutorials) · [Telegram Group](https://t.me/insidelabs) · `@AI_1ns1de`

## License
Released under the [MIT License](LICENSE). Built by **Inside Labs**.
