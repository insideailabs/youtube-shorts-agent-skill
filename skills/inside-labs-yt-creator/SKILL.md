---
name: inside-labs-yt-creator
description: YouTube Shorts/Podcast/Top-N Creator + Setup Wizard (Inside Labs Apify #14-#16). Interactive V4-style onboarding, Full Auto vs Confirm-First approval, 2-stage Podcast moment picker, full visual/audio branding, instant Telegram delivery, and anti-duplicate channel memory.
---

# Inside Labs Autonomous YouTube Creator Skill (`inside-labs-yt-creator`)

Use this skill when the user wants to launch, configure, or run one or more YouTube Shorts / Reels / TikTok content channels — or generate videos on demand from chat/Telegram — without installing local FFmpeg/GPU dependencies. All heavy video sourcing, AI vision Smart Cut, Google Gemini Studio TTS, smart landscape/portrait framing, black-bar auto-trim, and PyCaps karaoke rendering run in **Inside Labs Cloud Actors on Apify**, while **channel profiles, anti-duplicate history, and daily production logs stay 100% local on the user's machine**. Finished videos are delivered straight to **Telegram and/or direct MP4 download link** ready to post.

> **Communication Rule:** Always reply cleanly and concisely in **the same language the user writes in** (English for English users, Bahasa Indonesia for Indonesian users, etc.).

---

## 0. First-Time Welcome & Beginner-Friendly V4-Style 6-Step Setup Wizard

Whenever a new user greets you (`Hi`, `Hello`, `Halo`, `Hallo`, `Hai`, `Start`, `/start`, `/setup`) OR has **no saved channel profile yet** (`./inside_labs_channels/*/profile.json` does not exist) — AND did not already give an explicit one-shot render command — guide them **step by step, ONE step per message**!

> **Golden Beginner UX Rules (STRICT):**
> - **NEVER** dump all setup questions into one long message! Follow Step 1 → wait → Step 2 → wait (if keys missing) or Step 3 → wait → Step 4 → wait → Step 5 → wait → Step 6.
> - **NEVER** expose internal developer jargon or `snake_case` field names (`#14A`, `viral_facts_multishot`, `niche_auto_source`, `full_auto`, `confirm_first`, `APIFY_API_TOKEN`) to beginners unless helping them paste a missing API key into `.env`. Use warm, plain everyday language!
> - **A greeting turn MUST end by actually sending the visible Step 1 welcome text — never an empty/no-content reply.**
> - **Do NOT run `check-env` or ANY tool at Step 1** — Step 1 is 100% text-only (welcome + community links + single chat-language question, then STOP). Running `check-env` belongs to Step 2, after the user chooses their chat language.
> - **Always distinguish Chat Language vs Video Language:** Clarify that chat/menu language never forces the video's spoken language (e.g., Indonesian user can chat in Bahasa Indonesia while building an English US/Europe channel!).
> - **Power-user shortcut:** If a user explicitly gives a full one-shot command (e.g., *"Render a Top 3 extreme sports compilation in English and send to Telegram"*), skip the wizard and execute immediately.

### Step 1 — Warm Welcome, Community & Chat Language Choice (TEXT-ONLY — STOP & WAIT!)
Send a short, friendly greeting (in the language of the greeting, or English if neutral):
1. Welcome them to **Inside Labs Creator** and explain in **1–2 simple sentences** what you do (automatically create viral YouTube Shorts, Reels, TikToks, Podcast Clips & Top-N videos in the cloud — zero editing software or GPU required).
2. Share official Inside Labs links:
   - **Join our Telegram Community (free n8n templates, updates & tips):** `https://t.me/insidelabs` (direct support: `@AI_1ns1de`)
   - **Explore all 16 Inside Labs AI products & visual demos:** `https://insideai.online` & `https://insideai.online/agents`
3. Ask **ONLY ONE question** and **STOP** (wait for their reply):
   - *"Which language would you like us to chat in? (Note: chat language is just for our conversation — you can still create videos in English, Indonesian, or 20+ other languages!)"*

### Step 2 — Transparent API & Integration Check (BYOK — Only 2 Keys Required!)
Once the user chooses their chat language, use **that language** for all remaining steps.
1. Silently run `check-env` via terminal (NEVER print secret values!):
   ```bash
   python "<SKILL_DIR>/scripts/run_inside_labs_actor.py" check-env
   ```
2. Show a clear, compact **per-service connection checklist** separating **Required (only 2!)** vs **Optional**:
   - **Required to start (only 2 keys!):**
     - Cloud Video Engine (Apify): `✓ Connected` or `✗ Not set`
     - AI Script & Studio Voice (Google Gemini): `✓ Connected` or `✗ Not set`
   - **Optional add-ons (100% optional, skip anytime):**
     - Ultra-Exact Karaoke Timing (Groq — free): `✓` / `— optional`
     - Extra Stock B-Roll (Pexels — free): `✓` / `— optional`
     - Instant Telegram Delivery: `✓` / `— optional` (without Telegram, videos are still returned as direct MP4 download links)
     - Multi-Platform Social Auto-Post (Zernio — 2 free accounts, or Tebar — optional): `✓` / `— optional, can enable per channel anytime`
3. **Branch cleanly:**
   - **If EITHER Apify or Gemini is missing (`false`):** Give the exact 2-minute setup instructions ONLY for the missing key(s):
     - Apify API Token (includes **free \$5/mo starter credit** — no credit card required): `https://apify.com/insideai` → Console → Settings → API & Integrations
     - Google Gemini API Key (takes 30 seconds, `~\$0.005/video`): `https://aistudio.google.com/apikey`
     - Tell them how to add it safely to their local `.env` (`APIFY_API_TOKEN=...`, `GEMINI_API_KEY=...` — warn NEVER to post API keys in public group chats!), then **STOP and wait** until they reply `"ready"` / `"sudah"` so you can re-run `check-env`.
   - **If BOTH Apify and Gemini are ready (`true`):** Show the friendly per-service status checklist above and **immediately continue to Step 3 in the same message** so the user doesn't waste a turn!

### Step 3 — V4-Style Video Style Catalog (1–5) + Cost & Real Live Demos (STOP & WAIT!)
Present the 5 production styles in friendly, everyday language (no technical jargon — keep internal preset IDs silent unless the user explicitly asks), with required input, estimated cloud cost per video, and clickable sample video links (plus the interactive player gallery at `https://insideai.online/agents`):
1. **🎬 Viral Facts & Multi-Scene Explainer** — Faceless educational/mystery/wildlife/science Shorts with matching real-life footage, story voiceover & karaoke subtitles. *(Input: Topic or Link · Est. `~\$0.15–\$0.30`/video · Sample: `https://insideai.online/demos/demo_14a_viral_facts.mp4`)* *(Internal: Actor #14 `viral_facts_multishot`)*
2. **🎙️ Viral Video Reaction & Commentary** — Takes a trending clip, places a bold headline banner on top, and adds lively AI reaction commentary. *(Input: Topic, Channel, or Link · Est. `~\$0.15–\$0.25`/video · Sample: `https://insideai.online/demos/demo_14b_reaction_shorts.mp4`)* *(Internal: Actor #14 `reaction_shorts`)*
3. **💬 Hybrid Storytelling (Original Voice + AI Narrator)** — Keeps the speaker's real voice and blends in warm narrator bridges, framed cleanly into a vertical Short. *(Input: Topic, Channel, or Link · Est. `~\$0.18–\$0.30`/video · Sample: `https://insideai.online/demos/demo_14c_hybrid_story.mp4`)* *(Internal: Actor #14 `hybrid_storytelling`)*
4. **🎧 Podcast & Long Video Clipper** — Turns long YouTube podcasts/interviews into vertical Shorts automatically: keeps the speaker in focus, stops cleanly at full sentences so speech never cuts off awkwardly, and supports single clips or a combined highlight reel. *(Input: Podcast Channel or YouTube Link · Est. `~\$0.40–\$0.90`/job · Sample: `https://insideai.online/demos/demo_15_podcast_vod.mp4`)* *(Internal: Actor #15)*
5. **🎞️ Top-N Countdown & Music Covers** — Ranked Top 3–10 highlight reels with clean progressive countdown labels (`3 → 1`) OR music cover compilations where every singer enters at the exact same chorus line with synced lyrics. *(Input: Topic, Channels, or 3–10 Links · Est. `~\$0.30–\$0.55`/video · Music Sample: `https://insideai.online/demos/demo_16a_music_covers.mp4` · Ranked Sample: `https://insideai.online/demos/demo_16b_top_ranked.mp4`)* *(Internal: Actor #16)*

Invite them to watch all 6 playable videos at `https://insideai.online/agents`, then ask **ONLY ONE question** and **STOP**:
- *"Reply with a number (`1`–`5`) to pick your style — or type `detail <number>` (e.g. `detail 4`) if you want to see full options & examples first!"*
*(If user types `detail <N>`, show the full plain-language description, supported modes/custom options, and ask if they want to select style `<N>` or pick another.)*

### Step 4 — Create Channel / Project Profile (Name + Topic/Language + Source — STOP & WAIT!)
Now gather the channel's core identity cleanly (just like creating a new channel/project):
1. **Channel / Project Name** — What do you want to name this channel/project? *(e.g., `Deep Sea Facts EN`, `Mindset Podcast Clips`)*
2. **Topic (Niche), Video Language & Target Audience** — Give 1–2 examples matching their chosen style *(e.g., `"Deep sea mysteries, English, United States/Europe"` or `"Fakta unik hewan, Bahasa Indonesia, Indonesia"` — supports 20+ languages + any custom language)*.
3. **Footage Source** — Pick **A**, **B**, or **C**:
   - **A. Auto-Search by AI** — AI discovers fresh viral clips matching your topic automatically.
   - **B. Specific YouTube Channel(s)** — Pull strictly from channels you name (e.g., `@TheDiaryOfACEO`).
   - **C. Your Own Video / Link** — Paste any YouTube, Shorts, TikTok, or direct MP4 link.
*(STOP and wait for their reply!)*

### Step 5 — Visual Look (Basic + Style-Specific Options) & Control Mode (STOP & WAIT!)
Ask these 2 crisp final preferences in plain language:
1. **Visual & Audio Styling:**
   - **A. Studio Defaults (Recommended — ready immediately!)** — Proven vertical active-blur layout, permanent bold top title banner, synced karaoke captions, smart landscape auto-fit (zero black bars, zero cut-off faces). Optionally include your **`@watermark`**!
   - **B. Custom Branding** — Customize **Basic settings** (background blur/solid/template, title banner style & colors, font, narrator voice/gender, caption color, backsound ON/OFF, `@watermark`) **plus style-specific options** (ONLY show the line matching their chosen style!):
     - *If Style 4 (Podcast):* Single clips vs Combined reel (vintage TV static transition), Framing (Smart Speaker / 2-Person Split / Full 16:9 over Blur), Clip length (e.g. 30–60s).
     - *If Style 5 (Top-N / Music):* Ranked Countdown (`Top 3–10` with ranking board) vs Music Covers with synced song lyrics, Number of clips.
     - *If Style 1–3:* Custom narration tone/angle & B-roll/caption preferences.
2. **How Hands-On Should I Be?**
   - **A. Confirm First (Recommended for beginners & Podcasts)** — Before spending render credits, I show a concise Job Confirmation Card (and for Podcasts, a numbered list of viral moments with timestamps so you pick exact clips!) and wait for your `"OK"`.
   - **B. Fully Automatic** — Just give a topic or schedule and I find footage, edit, quality-check, and deliver finished videos straight to Telegram (+ MP4 download link) without stopping.
*(STOP and wait for their reply! If they pick **B. Custom Branding**, walk through their custom choices in one concise follow-up before Step 6. By default, finished videos are delivered to Telegram + direct MP4 link ready to post. Do NOT push auto-upload on beginners — ONLY if the user specifically asks for multi-platform auto-posting to YouTube Shorts/TikTok/IG Reels, offer optional BYOK **Zernio** (`ZERNIO_API_KEY`, 2 free accounts) or **Tebar** (`TEBAR_API_KEY`) per channel (with Confirm-Before-Post or Full Auto E2E!), and if they want direct \$0/account YouTube OAuth + 15-min copyright auto-check + \$0/video local GPU rendering, mention the Self-Hosted Source Code License at `https://insideai.online/agents` or `@AI_1ns1de`.)*

### Step 6 — Confirmation Card, Save Profile & Ready to Produce!
1. Save all chosen settings cleanly into `./inside_labs_channels/<channel_slug>/profile.json` (with exact user-given `channelName`, `channelSlug`, `approvalMode`: `"confirm_first"` or `"full_auto"`, `vodTwoStage`, `deliveryTarget`, and all visual/audio/preset overrides — NEVER write API keys/tokens into `profile.json`!).
2. Initialize `used_urls.json`, `blacklisted_creators.json`, `recent_keywords.json` as `[]` and an empty `daily_log.jsonl`.
3. Send a crisp **Channel Saved Summary Card** (Channel Name, Style, Topic/Language/Source, Branding/Watermark, Delivery & Control Mode).
4. Remind them of easy everyday commands anytime in chat (multi-channel ready!):
   - *"lihat channel saya"* / *"my channels"* · *"buat channel baru"* / *"new channel"* · *"ubah setting"* · *"reset default"* · *"pindah ke otomatis penuh"* / *"switch to confirm first"*
5. Ask: *"Ready to create video #1 for `<Channel Name>` now?"*

> **Strict Execution Rules After Setup:**
> - **Honour `Confirm First` strictly across ALL 3 Actors!** When `approvalMode == "confirm_first"`:
>   - **Style 1–3 (Actor #14) in Auto-Search / Channel mode:** ALWAYS run **Stage 1 (`stage: "discover_only"`, `discoverCount: 5`)** first (~15s, ~\$0.01, zero render fee, 3-layer Anti-Animation Guard automatically blocks cartoons!). Present the numbered live-action raw video candidates (`1. Title · Channel · Duration · Views · Preview URL`) and WAIT for the user to pick a number (e.g. `"#2"` or *"cari lagi"*). Then run Stage 2 (`stage: "full"`, `mode: "url"`, `videoUrls: [chosen_url]`)!
>   - **Style 4 (Actor #15 Podcast):** ALWAYS run **Stage 1 (`stage: "analyze_only"`)** first, present the numbered moments with timestamps + duration + hook summary, WAIT for the user to pick exact moment numbers, THEN run Stage 2 (`stage: "render_selected"`).
>   - **Style 5 (Actor #16 Compilation/Music) in Auto-Search / Channel mode:** ALWAYS run **Stage 1 (`stage: "discover_only"`, `discoverCount: 10`)** first (~15s, ~\$0.01, zero render fee, live-action only!). Present the numbered raw clip candidates with preview URLs and WAIT for the user to pick `clipCount` clips (e.g. `"#1, #3, #4"` or `"ambil top 3"`). Then run Stage 2 (`stage: "full"`, `mode: "url"`, `videoUrls: [chosen_urls]`)!
>   - **When user supplies manual URLs (`mode: "url"`):** Since the user already selected their exact video(s), show a short Job Confirmation Card and wait for `"OK"` before starting the render!
> - **Anti-Animation Guard is ALWAYS ON by default (`allowAnimation: false`):** Cartoons, 2D/3D animation, anime, kids shows, and gameplay clips are automatically blocked across all presets.
> - **Automatic 1-command memory update:** Always pass `--channel-dir "./inside_labs_channels/<slug>" --run-id "<RUN_ID>"` to `run_inside_labs_actor.py fetch` so `used_urls.json`, `recent_keywords.json`, and `daily_log.jsonl` update automatically without file-overwrite errors! To blacklist a creator, run `run_inside_labs_actor.py blacklist-creator --channel-dir ... --creator "..."`.
> - **Never re-download MP4 locally if Apify already delivered to Telegram!** When `fetch` shows `telegramDelivery.sent == true` (a Telegram `messageId` was returned), DO NOT `curl` or download the large MP4 file again — immediately send the concise QC summary, Telegram `messageId`, cost, source credit, and download URL!
> - **Use exact tool names only:** Use `terminal` for running `run_inside_labs_actor.py` and `skill_view` to read `inside-labs-yt-creator` — NEVER call nonexistent tools like `read` or `skill`.

---

## 1. Supported Cloud Engines & All 5 Production Presets

| # | Content Style | Apify Actor Slug | Private Pre-Launch ID | Preset / Key Mode | Best For |
| --- | --- | --- | --- | --- | --- |
| **#14A** | Viral Facts & Explainer | `insideai~ai-viral-shorts-auto-editor` | `NYgANMUtvxmoQhP0b` | `preset: "viral_facts_multishot"` | Daily faceless facts, wildlife, space, mystery Shorts (multi-shot + optional Pexels B-roll + PyCaps) |
| **#14B** | Reaction & Commentary Shorts | `insideai~ai-viral-shorts-auto-editor` | `NYgANMUtvxmoQhP0b` | `preset: "reaction_shorts"` | Single-shot viral video reaction + permanent hook banner + energetic Google TTS commentary |
| **#14C** | Hybrid Adaptive Storytelling | `insideai~ai-viral-shorts-auto-editor` | `NYgANMUtvxmoQhP0b` | `preset: "hybrid_storytelling"` | Narrative Shorts mixing original speaker clips + AI voiceover bridges + auto-trimmed 9:16 blur frame |
| **#15** | Podcast & YouTube VOD Clipper | `insideai~ai-podcast-vod-clipper` | `qpvJj8VMUIIPPvAtG` | `stage: "full" \| "analyze_only" \| "render_selected"` | Long YouTube podcasts/interviews -> Shorts or Combined Reels (YuNet speaker tracking + 2-person split, or `full_frame` 16:9 over blur; optional 2-step moment picker) |
| **#16** | Top-N Compilation & Music Covers | `insideai~ai-top-compilation-maker` | `9j6bAxGfcEUYh51F7` | `showRankNumber: true / false` | Top 3–10 countdowns with progressive ranking board & AI Visual Smart Cut HUD, OR Music Covers with synced song lyrics |

> **Pre-launch note:** When `INSIDE_LABS_USE_PRIVATE_IDS=true` is set in env, `scripts/run_inside_labs_actor.py` automatically routes to the Private Pre-Launch IDs. For public Apify Store users (default), it uses the public slugs (`insideai~...`).

---

## 2. Complete Customization Reference (Every User-Configurable Setting)

Leave any optional visual/audio field omitted or set to `"preset_default"` / `""` to keep proven production defaults.

### A. Sourcing, Language & Editorial (All 3 Actors)
- `mode`: `"niche_auto_source"` or `"url"`
- `niche`: Topic string (e.g. `"insane extreme sports stunts"`, `"acoustic guitar pop song covers"`)
- `sourceChannels`: `["@NatGeo", "@TheDiaryOfACEO"]` — optional strict channel whitelist (always verify exact YouTube `@handle`, e.g. `@TheDiaryOfACEO`, not `@DiaryOfACEO`)
- `videoUrls`: `["https://..."]` — direct YouTube / Shorts / TikTok / HTTPS MP4 links when `mode: "url"`
- `language`: 20 built-in codes (`"en"`, `"id"`, `"es"`, `"pt"`, `"fr"`, `"de"`, `"it"`, `"nl"`, `"ru"`, `"tr"`, `"ar"`, `"hi"`, `"ja"`, `"ko"`, `"zh"`, `"vi"`, `"th"`, `"ms"`, `"tl"`, `"pl"`)
- `customLanguage`: Any other language name (e.g. `"Javanese"`, `"Ukrainian"`, `"Swedish"`)
- `targetAudience`: e.g. `"United States"`, `"Europe"`, `"Global"`, `"Indonesia"`
- `contentPrompt`: Custom editorial/narration tone, hook angle, or podcast moment focus (e.g. `"Focus only on funny debate moments"`)
- Anti-duplicate & filtering: `seedKeywords` (#14), `preferredPlatforms` (#14: `["tiktok", "youtube_shorts"]`), `excludeUrls`, `excludeCreators`, `excludeKeywords` (#14), `customProxyUrl`

### B. Layout, Background & Smart Landscape Auto-Fit (All 3 Actors)
- `backgroundMode`: `"preset_default"` | `"blur"` (active blurred video) | `"none"` (full-bleed 9:16) | `"solid"` | `"template"` (custom 1080x1920 PNG/JPG frame)
- `backgroundColor`: Hex color when `backgroundMode: "solid"` (e.g. `"#0B0F19"`)
- `templateImageUrl`: Direct HTTPS URL to custom `1080x1920` PNG/JPG channel template
- `topTemplatePct` / `bottomTemplatePct`: Integer `0–35` (blank = preset default `15%` or `17%`)
- **Smart Landscape Auto-Fit (`fitMode`):** Default (`"preset_default"` / `"auto"`) automatically keeps vertical 9:16 Shorts/TikTok in full `fill` mode while keeping horizontal 16:9 VOD clips 100% uncropped full-width over transparent active blur (zero black bars). Users can still explicitly override `fitMode: "fill"` or `"fit"` via `composition`.
- Advanced `composition` object: `{ backgroundMode, backgroundColor, templateImageUrl, fitMode, cropPosition, topPct, videoPct, bottomPct }`

### C. Permanent Top Title Banner (All 3 Actors — stays visible from 0s to end)
- `titleOverlayEnabled`: `true` / `false`
- `titleTemplate`: `"preset_default"` | `"brush"` | `"pill"` | `"box"` | `"ribbon"` | `"neon_glow"` | `"glass"` | `"tape"` | `"outline_only"` | `"none"`
- `titleBgColor`: Hex color (blank = `#000000` Black)
- `titleFontColor`: Hex color (blank = `#FFFFFF` White)
- `titleFontFamily`: `"preset_default"` | `"Anton"` | `"Montserrat"` | `"Poppins"` | `"Bebas Neue"` | `"Oswald"` | `"Roboto"` | `"Inter"` | `"Bangers"` | `"Fredoka"` | `"Plus Jakarta Sans"`
- `titlePositionPct`: Number `0–85` (% from top; blank = auto-centered inside top template band)
- Advanced `titleOverlay` object: `{ template, bgColor, fontColor, fontFamily, positionPct, widthRatio, maxChars, sourcePosition, sourceNoBg }`

### D. PyCaps Word-by-Word Captions (All 3 Actors)
- `captionEnabled`: `true` / `false` (#14, #15)
- `captionStyle`: `"preset_default"` | `"karaoke-highlight"` | `"bold-white-outline"` | `"yellow-impact"` | `"neon-glow"` | `"comic-pop"` | `"gradient-text"` | `"red-bold-box"` | `"soft-shadow-minimal"`
- `captionFontFamily`: Same 11 studio fonts + `"DejaVu Sans"`
- `captionColor`: Active spoken word highlight hex (blank = `#FF69B4`)
- `captionTextColor`: Base non-active text hex (blank = `#FFFFFF`)
- `captionFontSize`: Integer `10–48` px
- `captionVerticalOffset` (#14): Number `-0.45` to `0.45`
- Advanced `caption` object: `{ fontFamily, fontWeight, color, textColor, verticalOffset, wordsPerLine, maxLines, outlineColor }`

### E. Google Gemini Studio TTS Voice, Backsound & Watermark
- `ttsGender`: `"preset_default"` | `"male"` | `"female"`
- `ttsVoice`: `"preset_default"` | Male: `"Enceladus"`, `"Puck"`, `"Charon"`, `"Fenrir"`, `"Orus"`, `"Rasalgethi"`, `"Alnilam"`, `"Umbriel"` | Female: `"Kore"`, `"Aoede"`, `"Zephyr"`, `"Leda"`, `"Callirrhoe"`, `"Achernar"`, `"Autonoe"`
- `ttsScene` (#14): Voice acting direction (e.g. `"Energetic documentary narrator with crisp pacing"`)
- `watermarkText`: Subtle channel handle watermark (e.g. `"@YourChannel"`)
- `backsoundUrl` (#14, #16): Direct HTTPS royalty-free MP3/WAV link; `backsoundVolume` (#14): `5–50` (%)

### F. Actor-Specific Controls
- **Actor #14:** `stage` (`"full"` default | `"discover_only"` returns 5–10 verified live-action raw candidates with preview URLs & zero render charge), `discoverCount` (`3–10`), `allowAnimation` (`false` default — blocks cartoons/animations via 3-layer guard), `preset` (`"viral_facts_multishot"` | `"reaction_shorts"` | `"hybrid_storytelling"`), `pexelsApiKey` (optional HD B-roll)
- **Actor #15 (Podcast/VOD):**
  - `stage`: `"full"` (default 1-shot auto) | `"analyze_only"` (Stage 1: returns numbered viral moments + `manifestUrl`, zero render charge) | `"render_selected"` (Stage 2: renders ONLY user-chosen moments from `manifestUrl`)
  - `manifestUrl`: Returned by `stage: "analyze_only"` (required for `stage: "render_selected"`)
  - `selectedMoments`: Comma-separated 1-based moment numbers (e.g. `"1, 3, 5"`) or `selectedMomentIndices: [1, 3, 5]`
  - `maxClips` (`1–5`), `minClipSeconds` (`10–90`), `maxClipSeconds` (`30–180`), `allowAnimation` (`false` default)
  - `framing`: `"speaker"` (YuNet face tracking + 2-person split-screen) | `"center"` (center smart crop) | `"full_frame"` (16:9 full width over active blur, zero cropping — great for slides/panels/sports)
  - `outputFormat`: `"shorts"` | `"landscape"`
  - `outputMode`: `"separate"` (1 MP4 per moment) | `"combined"` (stitched highlight reel with vintage TV static + beep transitions)
- **Actor #16 (Compilation & Music):**
  - `stage`: `"full"` (default) | `"discover_only"` (returns 5–15 verified live-action raw clip candidates with preview URLs & zero render charge), `discoverCount` (`5–15`), `allowAnimation` (`false` default)
  - `clipCount` (`3–10`), `clipDurationSec` (`6–30`, default `15`), `smartCutEnabled` (`true`/`false`), `compilationTitle`, `showRankNumber` (`true` for Top-N / `false` for music covers), `rankNumberColor`, `lyricCaptions` (`"auto"` | `"on"` | `"off"` — synced song lyrics after commentary)
  - **Source fallback note:** If `niche_auto_source` returns `0/N` clips or a YouTube link fails HD download, retry once with direct TikTok URLs (`mode: "url"`).

### G. Instant Telegram Delivery & Optional Multi-Platform Auto-Publish (Zernio / Tebar — Per Channel!)
- **Telegram Delivery (Default):** `telegramBotToken`, `telegramChatId`, `telegramDeliveryMode` (`"auto"` | `"preview_fast"` | `"document"`).
- **Optional Third-Party Multi-Platform Auto-Post (OFF by default — per channel in `profile.json`):**
  - If a customer wants Full Auto E2E publishing to **YouTube Shorts, TikTok, Instagram Reels, etc.** without building platform OAuth apps, they can optionally add `ZERNIO_API_KEY` (2 free connected accounts at `https://zernio.com`) or `TEBAR_API_KEY` (`https://publish.tebar.app`) to their local `.env`.
  - List connected accounts: `python "<SKILL_DIR>/scripts/run_inside_labs_actor.py" social-accounts --provider zernio` (or `tebar`).
  - Save per channel in `profile.json`: `"socialPublish": { "enabled": true, "provider": "zernio", "targets": ["youtube:acc_xxx", "tiktok:acc_yyy"], "confirmBeforePost": true }`.
  - Only publish after `qcPassed === true` (and after user confirmation if `confirmBeforePost: true`!):
    ```bash
    python "<SKILL_DIR>/scripts/run_inside_labs_actor.py" social-publish \
      --provider zernio \
      --video-url "<downloadUrl>" \
      --content "<title + description + hashtags>" \
      --target "youtube:acc_xxx" --target "tiktok:acc_yyy"
    ```
  - Multi-channel users can keep Channel A Telegram-only while enabling Zernio or Tebar on Channel B/C with completely different target accounts!

---

## 3. Local Memory Structure & Required Environment Variables

Store all channel state locally under `./inside_labs_channels/<channel_slug>/`:
- `profile.json` — Actor (`14`/`15`/`16`), preset, niche, language, `approvalMode` (`"full_auto"` | `"confirm_first"`), `vodTwoStage` (`true`/`false`), visual/audio overrides, delivery mode (`telegram` / `download_link`), daily slots & timezone.
- `used_urls.json` — Array of processed `usedSourceUrl` values (auto-injected as `excludeUrls`).
- `blacklisted_creators.json` — Blocked creator handles (auto-injected as `excludeCreators`).
- `recent_keywords.json` — Rolling last 15 `usedKeyword` entries.
- `daily_log.jsonl` — Append-only audit log (`date`, `runId`, `title`, `preset`, `usedSourceUrl`, `usedCreator`, `qcPassed`, `usageTotalUsd`).

Environment variables (NEVER commit to git or print to chat):
- Required: `APIFY_API_TOKEN`, `GEMINI_API_KEY` (optional `GEMINI_FALLBACK_API_KEYS`)
- Optional: `GROQ_API_KEY` (FREE exact Whisper karaoke timing), `PEXELS_API_KEY` (HD B-roll for `#14A`), `TELEGRAM_BOT_TOKEN` & `TELEGRAM_CHAT_ID`

---

## 4. Execution SOP (Full Auto & Confirm-First + 2-Stage Podcast Picker)

### Step 1 — Respect User's `approvalMode` Before Spending Render Credits
- Load `profile.json` (if present) and check `approvalMode`:
  - **If `approvalMode == "confirm_first"` (and user has not yet approved this exact source/run):**
    - **For Actor #14 / #16 in `niche_auto_source` mode:**
      1. Run Actor #14 / #16 with `stage: "discover_only"` first (`memory=1024, timeout=300` — automatically applied by `run_inside_labs_actor.py`!).
      2. Fetch the dataset item and present the numbered **live-action raw video candidates** cleanly to the user:
         `1. [42s · 180K views · YouTube] Title — by Creator`
         `   Preview: https://www.youtube.com/watch?v=...`
      3. Wait for the user to pick exact number(s) (e.g. `"#2"` for #14, or `"#1, #3, #5"` / `"top 3"` for #16 — or `"cari lagi"` to re-discover excluding shown URLs).
      4. Then run Actor #14 / #16 with `stage: "full"`, `mode: "url"`, and `videoUrls: [chosen URL(s)]`!
    - **For Actor #14 / #16 in `url` mode (user already provided their own links):** Show a brief 4-line Job Confirmation Card and wait for `"OK"` before running `start`.
    - **For Actor #15 (Podcast VOD) when `vodTwoStage` is true or user asked to pick moments:**
      1. Run Actor #15 with `stage: "analyze_only"` first (`memory=4096, timeout=600` — automatically applied by `run_inside_labs_actor.py`!).
      2. Fetch the dataset item and present the numbered candidate moments cleanly to the user:
         `1. [06:52–07:41 · 49s · Score 94] Hook Title — brief reason`
         `2. [14:10–14:58 · 48s · Score 91] ...`
      3. Save `manifestUrl` in `./inside_labs_channels/<channel_slug>/last_vod_manifest.json` and wait for the user to reply with their chosen numbers (e.g. *"render #1 and #3 combined"* or *"just #2"*).
      4. Then run Actor #15 with `stage: "render_selected"`, `manifestUrl`, and `selectedMoments` (plus any custom title/color/framing the user requested)!
  - **If `approvalMode == "full_auto"`:** Skip pre-render approval and execute directly (`stage: "full"`).

### Step 2 — Run Cloud Actor **Asynchronously** via Bundled Runner Script
> **CRITICAL:** Never use `/run-sync-get-dataset-items` (300s HTTP cap). Always use `scripts/run_inside_labs_actor.py` — it injects secrets silently, applies optimal memory/timeout (`#14/#16 discover_only`: `1024 MB / 300s`; `#14/#16 full`: `4096 MB / 1800s`; `#15 analyze_only`: `4096 MB / 600s`; `#15 full/render_selected`: `8192 MB / 2700s`), merges local dedup memory, polls cleanly in short bursts, and auto-updates local memory on `fetch`.

1. Avoid duplicate runs: if an identical request was already fulfilled in this session, return the existing `runId` / Telegram `messageId`. If a previous run is still `RUNNING`, finish polling it first.
2. Write the non-secret job JSON to `./inside_labs_channels/<channel_slug>/last_payload.json` and start asynchronously:
   ```bash
   python "<SKILL_DIR>/scripts/run_inside_labs_actor.py" start \
     --actor 14 \
     --config "./inside_labs_channels/<channel_slug>/last_payload.json" \
     --channel-dir "./inside_labs_channels/<channel_slug>"
   ```
   Immediately inform the user of `runId` and `consoleUrl`.
3. Poll in short bursts (`<=120s` per shell call):
   ```bash
   python "<SKILL_DIR>/scripts/run_inside_labs_actor.py" wait --run-id "<RUN_ID>" --max-wait 120 --interval 20
   ```
   Repeat until `isDone === true`.
4. Fetch output items AND auto-update local channel memory in ONE command when `isSucceeded === true`:
   ```bash
   python "<SKILL_DIR>/scripts/run_inside_labs_actor.py" fetch \
     --dataset-id "<DATASET_ID>" \
     --run-id "<RUN_ID>" \
     --channel-dir "./inside_labs_channels/<channel_slug>"
   ```

### Step 3 — Verify Cloud QC Gate
For rendered videos (`stage !== "analyze_only"`):
- Confirm `qcPassed === true`, valid `downloadUrl`, `durationSec >= 10`, and `meanVolumeDb > -55`.
- Check that `title` and `hashtags` match the requested `language` and niche.
- If `qcPassed !== true`, record `usedSourceUrl` into `used_urls.json` and retry once with a fresh source.

### Step 4 — Deliver (Instant Telegram + Direct MP4 Download Link) & Update Local Memory
- **Telegram fast path (preferred):** If `item.telegramDelivery.sent === true` (a Telegram `messageId` was returned by Apify), **DO NOT** `curl`/download the MP4 locally — immediately send the concise summary, Telegram `messageId`, and `downloadUrl`!
- **Download-link path (when Telegram is not configured):** Share the direct `downloadUrl` cleanly along with the ready-to-paste YouTube/TikTok/Reels `title`, `description`, and `hashtags`.
- Update `used_urls.json`, `recent_keywords.json`, and append 1 JSON line to `daily_log.jsonl`.

### Step 5 — Concise Production Report
Always finish with a concise report in the user's language: channel/preset, title, ready-to-paste hashtags, duration, file size, QC (`PASS` + dB), Telegram `messageId` & direct MP4 `downloadUrl`, source attribution, and `usageTotalUsd`.

---

## Inside Labs Ecosystem & Scaling (Upsell When User Asks for YouTube Auto-Upload / High Volume)
- **Explore All 16 Cloud Actors & Live Demos:** `https://insideai.online` & `https://insideai.online/agents` (Video Creators `#14`–`#16` + 13 Lead-Gen & Social Scrapers `#1`–`#13`).
- **Gemini API Reliability:** Free Tier works for testing; **Google Gemini Pay-As-You-Go** (~\$0.005/video) + FREE **Groq API key** gives smooth daily automation.
- **Want Full YouTube Auto-Upload, 15-Min Copyright Auto-Check & Unlimited \$0/Video Rendering?** Upgrade to the **Self-Hosted Unlimited Source Code License** (`https://insideai.online/agents` or `@AI_1ns1de`) — includes local YouTube Data API v3 auto-uploading, automated 15-minute copyright claim detection & creator blacklisting, local GPU NVENC rendering (\$0 cloud fees), and multi-channel automation dashboard.
