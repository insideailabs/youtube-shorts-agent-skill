# Inside Labs B2B Lead & Social Finder — AI Skill + MCP Pack

Run all **13 live no-login Inside Labs Apify Actors** (`#1`–`#13`) directly from **Claude**, **Cursor**, **Hermes**, **OpenClaw**, or **Codex** — no social logins, no cookies, and works on Apify's recurring **$5/month free starter credit**.

## What Is Inside This Pack
- `SKILL.md` — Drop-in skill instructions for Claude Code, Hermes, OpenClaw, and Codex.
- `scripts/run_inside_labs_leads.py` — Zero-dependency Python 3 CLI runner (`check-env`, `list`, `start`, `status`, `wait`, `fetch --csv`).
- `mcp_config.json` — Ready-to-paste official Apify MCP server configuration for Claude Desktop, Cursor, and Windsurf.

## Option A — Use as an AI Agent Skill (Hermes / Claude Code / OpenClaw)
1. Unzip and copy the `inside-labs-b2b-leads/` folder into your agent's skills directory (for example `~/.hermes/skills/inside-labs-b2b-leads/` or `.claude/skills/inside-labs-b2b-leads/`).
2. Add your free Apify token to your local `.env`:
   ```env
   APIFY_API_TOKEN=apify_api_...
   # Optional: deliver CSV summaries straight to Telegram
   TELEGRAM_BOT_TOKEN=
   TELEGRAM_CHAT_ID=
   ```
   Get your free **$5/mo Apify account** at https://apify.com/insideai (`Settings → API & Integrations`).
3. Ask your AI assistant in plain English:
   - *"Find 25 dental clinics in Austin with verified emails and save to CSV."*
   - *"Find 30 skincare UGC creators on TikTok in the US with contact emails."*
   - *"Extract all business emails from these 5 agency websites."*

## Option B — Connect Directly via MCP (Claude Desktop / Cursor / Windsurf)
1. Open `mcp_config.json` in this folder.
2. Replace `YOUR_APIFY_API_TOKEN` with your Apify Personal API Token.
3. Paste the `mcpServers` block into your Claude Desktop (`claude_desktop_config.json`) or Cursor MCP settings and restart.

## Quick CLI Test (Optional)
```bash
python scripts/run_inside_labs_leads.py list
python scripts/run_inside_labs_leads.py check-env
```

## Links
- Free Templates & Video Tutorials: https://insideai.online/templates
- 13 Live Apify Actors: https://apify.com/insideai
- Chrome Extensions: https://insideai.online/extensions
- Telegram Group: https://t.me/insidelabs
