# Inside Labs — Free n8n Templates, AI Agent Skills & MCP Packs

[![Website](https://img.shields.io/badge/Website-insideai.online-111115?style=flat-square)](https://insideai.online/templates)
[![Apify Store](https://img.shields.io/badge/Apify_Store-16_Live_Actors-00C853?style=flat-square)](https://apify.com/insideai)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](LICENSE)
[![Telegram Community](https://img.shields.io/badge/Telegram-Join_Community-26A5E4?style=flat-square)](https://t.me/insidelabs)

Official open-source **n8n workflow templates**, **AI Agent Skills (`SKILL.md`)**, and **MCP configurations** built by **[Inside Labs](https://insideai.online)**.

Start testing for **$0** using [Apify's recurring $5/month free starter credit](https://apify.com/insideai) and a free [Google AI Studio Gemini API key](https://aistudio.google.com/apikey) — zero social account logins, zero cookies, and zero ban risk.

---

## What's Inside This Repository

### 1. Free n8n Workflows (`n8n-templates/`)
All workflows use **100% built-in core n8n nodes** (no custom community plugins needed) and work on both **n8n Cloud** (14-day free trial) and **self-hosted n8n**.

| Workflow | Category | What It Does | File |
|---|---|---|---|
| **AI Shorts, Podcast & Top-N Video Bot** | Video Automation | Turns topics, links, or long podcasts into vertical 1080×1920 videos delivered to Telegram, with raw-clip previews and optional auto-posting via Zernio or Tebar. | [`inside_labs_telegram_shorts_bot_n8n_template.json`](n8n-templates/video-automation/inside_labs_telegram_shorts_bot_n8n_template.json) |
| **All-in-One Lead & Social Finder (#1–#13 → Telegram CSV)** | Lead Generation | Runs any of Inside Labs' 13 no-login Apify lead & social tools from one workflow and sends an Excel-ready CSV file straight to Telegram. | [`inside_labs_universal_lead_scraper_n8n_template.json`](n8n-templates/lead-generation/inside_labs_universal_lead_scraper_n8n_template.json) |
| **Google Maps + Website Email → Google Sheets** | Lead Generation | Finds local businesses on Google Maps, scans their websites for verified emails, deduplicates, and writes clean rows directly to Google Sheets. | [`inside_labs_gmaps_cold_email_n8n_template.json`](n8n-templates/lead-generation/inside_labs_gmaps_cold_email_n8n_template.json) |

### 2. Free AI Agent Skills & MCP Packs (`agent-skills/`)
Works with **Claude Desktop**, **Claude Code**, **Cursor**, **Hermes Agent**, **OpenClaw**, and **Codex**.

| Skill / MCP Pack | Works With | What It Automates | Folder |
|---|---|---|---|
| **AI Video Creator Skill (`inside-labs-yt-creator`)** | Claude Code · Hermes · OpenClaw | Interactive onboarding, duplicate-free footage sourcing, raw-clip previews, and automated rendering across all 3 Inside Labs Video Actors (`#14`, `#15`, `#16`). | [`agent-skills/inside-labs-yt-creator/`](agent-skills/inside-labs-yt-creator/) |
| **B2B Lead & Social Finder Skill + MCP (`inside-labs-b2b-leads`)** | Claude · Cursor · Hermes · MCP | Control all 13 live no-login Lead & Social Actors (`#1`–`#13`) from chat or paste [`mcp_config.json`](agent-skills/inside-labs-b2b-leads/mcp_config.json) straight into Claude Desktop / Cursor. | [`agent-skills/inside-labs-b2b-leads/`](agent-skills/inside-labs-b2b-leads/) |

> Prefer 1-click `.zip` downloads? Grab every pack directly at **[https://insideai.online/templates](https://insideai.online/templates)**.

---

## Watch Finished Video Examples (100% Generated Automatically)

Click any link below to watch real 1080×1920 vertical outputs produced by our cloud video engines:

| Style | Actor | Preview |
|---|---|---|
| **Viral Facts & Explainers** | [#14 AI Viral Shorts Auto-Editor](https://apify.com/insideai/ai-viral-shorts-auto-editor) | [Watch 39s HD Demo](https://insideai.online/demos/demo_14a_viral_facts.mp4) |
| **Reaction & Commentary Shorts** | [#14 AI Viral Shorts Auto-Editor](https://apify.com/insideai/ai-viral-shorts-auto-editor) | [Watch 34s HD Demo](https://insideai.online/demos/demo_14b_reaction_shorts.mp4) |
| **Hybrid Storytelling (Real Voice + Narrator)** | [#14 AI Viral Shorts Auto-Editor](https://apify.com/insideai/ai-viral-shorts-auto-editor) | [Watch 2m 15s HD Demo](https://insideai.online/demos/demo_14c_hybrid_story.mp4) |
| **Podcast & Long-Video Highlights** | [#15 AI Podcast & VOD Clipper](https://apify.com/insideai/ai-podcast-vod-clipper) | [Watch 40s HD Demo](https://insideai.online/demos/demo_15_podcast_vod.mp4) |
| **Chorus-Synced Music Cover Compilations** | [#16 AI Top-N & Music Cover Maker](https://apify.com/insideai/ai-top-compilation-maker) | [Watch 60s HD Demo](https://insideai.online/demos/demo_16a_music_covers.mp4) |
| **Top 3 → 1 Ranked Countdowns** | [#16 AI Top-N & Music Cover Maker](https://apify.com/insideai/ai-top-compilation-maker) | [Watch 60s HD Demo](https://insideai.online/demos/demo_16b_top_ranked.mp4) |

---

## Quick Start (2 Minutes)

### Option A — Run in n8n (No Coding)
1. Open [n8n Cloud](https://n8n.io) (14-day free trial) or your local self-hosted n8n instance.
2. Click **Import from File** and upload any `.json` file from `n8n-templates/`.
3. Double-click **Node 1** and paste your free [Apify API Token](https://apify.com/insideai) (`$5/mo` starter credit) — plus your free [Gemini API Key](https://aistudio.google.com/apikey) if running video templates.
4. Click **Execute Workflow** to test immediately, or enable the schedule trigger for daily runs.

### Option B — Connect via MCP (Claude Desktop / Cursor / Windsurf)
Paste [`agent-skills/inside-labs-b2b-leads/mcp_config.json`](agent-skills/inside-labs-b2b-leads/mcp_config.json) into your MCP settings and replace `YOUR_APIFY_API_TOKEN` with your Apify token:

```json
{
  "mcpServers": {
    "inside-labs-b2b-leads": {
      "url": "https://mcp.apify.com/?actors=insideai/google-maps-deep-email-combo,insideai/google-maps-email-scraper,insideai/deep-website-email-extractor,insideai/linkedin-b2b-email-finder,insideai/social-media-email-finder,insideai/instagram-email-scraper,insideai/tiktok-email-scraper,insideai/youtube-channel-email-scraper,insideai/facebook-email-scraper,insideai/twitter-x-email-scraper,insideai/tiktok-comments-fast-scraper,insideai/instagram-profile-fast-scraper,insideai/tiktok-instagram-fast-scraper",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_API_TOKEN"
      }
    }
  }
}
```

### Option C — Install as an AI Agent Skill (Hermes / Claude Code / OpenClaw)
1. Copy either folder inside `agent-skills/` into your agent's skills directory (for example `~/.hermes/skills/` or `.claude/skills/`).
2. Add `APIFY_API_TOKEN` (and `GEMINI_API_KEY` for video creation) to your local `.env` file.
3. Chat naturally: *"Find 25 dental clinics in Austin with verified emails and save to CSV"* or *"Let's set up my Inside Labs YouTube channel"*.

---

## All 16 Live Inside Labs Apify Actors

### Video Creators (3 Live)
- [#14 AI Viral Shorts & Niche Video Auto-Editor](https://apify.com/insideai/ai-viral-shorts-auto-editor) — From `$0.35 / video`
- [#15 AI Podcast & YouTube Long-Video Clipper](https://apify.com/insideai/ai-podcast-vod-clipper) — `$0.65 / clip`
- [#16 AI Top-N Countdown & Music Cover Compilation Maker](https://apify.com/insideai/ai-top-compilation-maker) — From `$0.45 / video`

### B2B & Social Lead Finders (13 Live — Zero Account Login Risk)
- [Google Maps + Deep Website Email Combo](https://apify.com/insideai/google-maps-deep-email-combo)
- [Google Maps Business & Email Finder](https://apify.com/insideai/google-maps-email-scraper)
- [Deep Website Email Extractor](https://apify.com/insideai/deep-website-email-extractor)
- [LinkedIn B2B Email Finder (No-Login)](https://apify.com/insideai/linkedin-b2b-email-finder)
- [All-in-One 6-Platform Social Email Finder](https://apify.com/insideai/social-media-email-finder)
- [Instagram Email Finder](https://apify.com/insideai/instagram-email-scraper) · [Instagram Profile Insights](https://apify.com/insideai/instagram-profile-fast-scraper)
- [TikTok Email Finder](https://apify.com/insideai/tiktok-email-scraper) · [TikTok Comments Fast Finder](https://apify.com/insideai/tiktok-comments-fast-scraper) · [TikTok & Instagram Trend Finder](https://apify.com/insideai/tiktok-instagram-fast-scraper)
- [YouTube Channel Email Finder](https://apify.com/insideai/youtube-channel-email-scraper)
- [Facebook Page Email Finder](https://apify.com/insideai/facebook-email-scraper)
- [X / Twitter Email Finder](https://apify.com/insideai/twitter-x-email-scraper)

---

## More from Inside Labs

- **Free Chrome Extensions:** [Deep Website Email Extractor](https://chromewebstore.google.com/detail/deep-website-email-extrac/iiblafkfnohehojapkghlhaihmlkckne) · [Google Maps Lead Extractor](https://chromewebstore.google.com/detail/google-maps-lead-extracto/mccnknecaecmnhnelahjmjdfonmfnfne)
- **Self-Hosted Video Studio ($0/video local PC rendering + scheduled uploads):** [https://insideai.online/agents](https://insideai.online/agents)
- **Video Tutorials & Live Proof:** [https://insideai.online/tutorials](https://insideai.online/tutorials) · [https://insideai.online/portfolio](https://insideai.online/portfolio)
- **Community & Support:** [Telegram Group](https://t.me/insidelabs) · `@AI_1ns1de` · `support@insideai.online`

---

## License

Released under the [MIT License](LICENSE). Built and maintained by **Inside Labs**.
