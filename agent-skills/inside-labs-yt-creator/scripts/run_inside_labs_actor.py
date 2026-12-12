#!/usr/bin/env python3
"""Inside Labs Cloud Video Runner (Actors #14, #15, #16) — Zero-Dependency Client.

Designed for autonomous AI Agents (Hermes, OpenClaw, Claude Code, Codex, Antigravity) so:
- Raw API tokens/keys are loaded strictly from environment variables (or .env) and NEVER printed.
- Runs start asynchronously with actor-tuned memory & timeouts:
  * Actor #14 & #16 (`full`): memory=4096 MB, timeout=1800s
  * Actor #14 & #16 (`discover_only`): memory=1024 MB, timeout=300s (fast live-action raw preview)
  * Actor #15 (`full` / `render_selected`): memory=8192 MB (2 vCPU), timeout=2700s
  * Actor #15 (`analyze_only`): memory=4096 MB, timeout=600s (fast transcript analysis)
- Short poll calls (`status` / `wait --max-wait 120`) never trip agent shell timeouts.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path
from typing import Any

ACTOR_REGISTRY = {
    "14": {
        "slug": "insideai~ai-viral-shorts-auto-editor",
        "private_id": "NYgANMUtvxmoQhP0b",
        "label": "Actor #14 — AI Viral Shorts & Niche Auto-Editor",
    },
    "15": {
        "slug": "insideai~ai-podcast-vod-clipper",
        "private_id": "qpvJj8VMUIIPPvAtG",
        "label": "Actor #15 — AI Podcast & YouTube VOD Clipper",
    },
    "16": {
        "slug": "insideai~ai-top-compilation-maker",
        "private_id": "9j6bAxGfcEUYh51F7",
        "label": "Actor #16 — AI Top-N Compilation & Music Cover Maker",
    },
}

DEFAULT_MEMORY_MB = 4096
DEFAULT_TIMEOUT_SECS = 1800
DONE_STATUSES = {"SUCCEEDED", "FAILED", "ABORTED", "TIMED-OUT"}


def _load_dotenv_if_present() -> None:
    """Load missing env vars from nearby .env files (without overriding existing env)."""
    p = Path(__file__).resolve()
    candidates = [Path.cwd() / ".env"]
    for idx in (2, 3, 4):
        if len(p.parents) > idx:
            candidates.append(p.parents[idx] / ".env")
    for env_file in candidates:
        if not env_file.is_file():
            continue
        try:
            for raw_line in env_file.read_text(encoding="utf-8", errors="ignore").splitlines():
                line = raw_line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, val = line.split("=", 1)
                key = key.strip()
                val = val.strip().strip('"').strip("'")
                if key and key not in os.environ and val:
                    os.environ[key] = val
        except OSError:
            continue


def _resolve_actor_target(actor_arg: str) -> tuple[str, str]:
    raw = str(actor_arg or "").strip()
    use_private = str(os.environ.get("INSIDE_LABS_USE_PRIVATE_IDS", "")).strip().lower() in {
        "1",
        "true",
        "yes",
    }
    key = raw.lstrip("#")
    if key in ACTOR_REGISTRY:
        meta = ACTOR_REGISTRY[key]
        return (meta["private_id"] if use_private else meta["slug"]), key
    for num, meta in ACTOR_REGISTRY.items():
        if raw in {meta["slug"], meta["slug"].replace("~", "/"), meta["private_id"]}:
            resolved = meta["private_id"] if (use_private and raw != meta["private_id"]) else raw.replace("/", "~")
            return resolved, num
    return raw.replace("/", "~"), "custom"


def _http_json(
    url: str,
    token: str,
    method: str = "GET",
    payload: dict[str, Any] | None = None,
    timeout: int = 30,
    extra_headers: dict[str, str] | None = None,
) -> dict[str, Any] | list[Any]:
    headers = {"Authorization": f"Bearer {token}", "Accept": "application/json"}
    if extra_headers:
        headers.update(extra_headers)
    data = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")[:500]
        raise RuntimeError(f"HTTP {exc.code}: {body}") from exc


def _load_json_list(path: Path, limit: int | None = None) -> list[str]:
    if not path.is_file():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, list):
            items = [str(x).strip() for x in data if str(x).strip()]
            return items[-limit:] if limit else items
    except Exception:
        pass
    return []


def _inject_secrets_and_memory(
    actor_num: str,
    payload: dict[str, Any],
    channel_dir: Path | None,
    send_to_telegram: bool,
) -> dict[str, Any]:
    out = dict(payload)

    gemini_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if gemini_key and not out.get("geminiApiKey"):
        out["geminiApiKey"] = gemini_key
    fallback_keys = os.environ.get("GEMINI_FALLBACK_API_KEYS", "").strip()
    if fallback_keys and not out.get("geminiFallbackApiKeys"):
        out["geminiFallbackApiKeys"] = fallback_keys
    groq_key = os.environ.get("GROQ_API_KEY", "").strip()
    if groq_key and not out.get("groqApiKey"):
        out["groqApiKey"] = groq_key
    pexels_key = os.environ.get("PEXELS_API_KEY", "").strip()
    if actor_num == "14" and pexels_key and not out.get("pexelsApiKey"):
        out["pexelsApiKey"] = pexels_key

    run_stage = str(out.get("stage") or "full").strip().lower()
    if send_to_telegram and run_stage not in ("analyze_only", "discover_only"):
        tg_token = (
            os.environ.get("INSIDE_LABS_TELEGRAM_BOT_TOKEN")
            or os.environ.get("TELEGRAM_BOT_TOKEN")
            or ""
        ).strip()
        tg_chat = (
            os.environ.get("INSIDE_LABS_TELEGRAM_CHAT_ID")
            or os.environ.get("TELEGRAM_CHAT_ID")
            or ""
        ).strip()
        if tg_token and tg_chat:
            out.setdefault("telegramBotToken", tg_token)
            out.setdefault("telegramChatId", tg_chat)
            out.setdefault("telegramDeliveryMode", "auto")

    if channel_dir is not None and not (actor_num == "15" and run_stage == "render_selected"):
        used_urls = _load_json_list(channel_dir / "used_urls.json", limit=200)
        blacklisted = _load_json_list(channel_dir / "blacklisted_creators.json")
        recent_kw = _load_json_list(channel_dir / "recent_keywords.json", limit=12)
        if used_urls:
            out["excludeUrls"] = list(dict.fromkeys([*out.get("excludeUrls", []), *used_urls]))
        if blacklisted:
            out["excludeCreators"] = list(dict.fromkeys([*out.get("excludeCreators", []), *blacklisted]))
        if actor_num == "14" and recent_kw:
            out["excludeKeywords"] = list(dict.fromkeys([*out.get("excludeKeywords", []), *recent_kw]))

    if actor_num == "16":
        out.setdefault("clipDurationSec", 15)
        out.setdefault("lyricCaptions", "auto")
        if "showRankNumber" not in out:
            niche = str(out.get("niche", "")).lower()
            is_music = any(w in niche for w in ("music", "cover", "song", "singer", "vocal", "acoustic", "lagu", "musik"))
            out["showRankNumber"] = not is_music

    return out


def _redact_payload(payload: dict[str, Any]) -> dict[str, Any]:
    secret_keys = {
        "geminiApiKey",
        "geminiFallbackApiKeys",
        "groqApiKey",
        "pexelsApiKey",
        "telegramBotToken",
        "customProxyUrl",
    }
    return {k: ("***SET***" if (k in secret_keys and v) else v) for k, v in payload.items()}


def cmd_start(args: argparse.Namespace) -> int:
    token = os.environ.get("APIFY_API_TOKEN", "").strip()
    if not token and not args.dry_run:
        print(json.dumps({"ok": False, "error": "APIFY_API_TOKEN environment variable is not set."}))
        return 1

    if args.config:
        payload = json.loads(Path(args.config).read_text(encoding="utf-8"))
    elif args.payload_json:
        payload = json.loads(args.payload_json)
    else:
        payload = {}

    actor_target, actor_num = _resolve_actor_target(args.actor)
    channel_dir = Path(args.channel_dir) if args.channel_dir else None
    full_payload = _inject_secrets_and_memory(
        actor_num=actor_num,
        payload=payload,
        channel_dir=channel_dir,
        send_to_telegram=not args.no_telegram,
    )

    if not full_payload.get("geminiApiKey") and not args.dry_run:
        print(json.dumps({"ok": False, "error": "GEMINI_API_KEY environment variable is not set."}))
        return 1

    run_stage = str(full_payload.get("stage") or "full").strip().lower()
    if run_stage == "discover_only" and actor_num in ("14", "16"):
        default_mem, default_timeout = 1024, 300
    elif actor_num == "15" and run_stage == "analyze_only":
        default_mem, default_timeout = 4096, 600
    elif actor_num == "15":
        default_mem, default_timeout = 8192, 2700
    else:
        default_mem, default_timeout = DEFAULT_MEMORY_MB, DEFAULT_TIMEOUT_SECS

    memory = int(args.memory) if (args.memory and int(args.memory) > 0) else default_mem
    timeout = int(args.timeout) if (args.timeout and int(args.timeout) > 0) else default_timeout
    url = f"https://api.apify.com/v2/acts/{urllib.parse.quote(actor_target, safe='~')}/runs?memory={memory}&timeout={timeout}"

    if args.dry_run:
        print(
            json.dumps(
                {
                    "ok": True,
                    "dryRun": True,
                    "actorTarget": actor_target,
                    "actorNumber": actor_num,
                    "memoryMb": memory,
                    "timeoutSecs": timeout,
                    "url": url,
                    "payloadRedacted": _redact_payload(full_payload),
                },
                indent=2,
            )
        )
        return 0

    resp = _http_json(url, token=token, method="POST", payload=full_payload, timeout=30)
    data = resp.get("data", {}) if isinstance(resp, dict) else {}
    run_id = data.get("id", "")
    act_id = data.get("actId", "")
    dataset_id = data.get("defaultDatasetId", "")
    print(
        json.dumps(
            {
                "ok": True,
                "runId": run_id,
                "actorId": act_id,
                "actorTarget": actor_target,
                "datasetId": dataset_id,
                "memoryMb": memory,
                "timeoutSecs": timeout,
                "status": data.get("status", "READY"),
                "telegramAutoDelivery": bool(full_payload.get("telegramBotToken") and full_payload.get("telegramChatId")),
                "consoleUrl": f"https://console.apify.com/actors/{act_id}/runs/{run_id}" if (act_id and run_id) else "",
            },
            indent=2,
        )
    )
    return 0


def _get_run_status(token: str, run_id: str) -> dict[str, Any]:
    resp = _http_json(f"https://api.apify.com/v2/actor-runs/{urllib.parse.quote(run_id)}", token=token, timeout=30)
    d = resp.get("data", {}) if isinstance(resp, dict) else {}
    status = str(d.get("status", "UNKNOWN"))
    act_id = d.get("actId", "")
    return {
        "ok": True,
        "runId": d.get("id", run_id),
        "actorId": act_id,
        "datasetId": d.get("defaultDatasetId", ""),
        "status": status,
        "statusMessage": d.get("statusMessage", ""),
        "isDone": status in DONE_STATUSES,
        "isSucceeded": status == "SUCCEEDED",
        "usageTotalUsd": d.get("usageTotalUsd", 0),
        "consoleUrl": f"https://console.apify.com/actors/{act_id}/runs/{run_id}" if (act_id and run_id) else "",
    }


def cmd_status(args: argparse.Namespace) -> int:
    token = os.environ.get("APIFY_API_TOKEN", "").strip()
    if not token:
        print(json.dumps({"ok": False, "error": "APIFY_API_TOKEN environment variable is not set."}))
        return 1
    info = _get_run_status(token, args.run_id)
    print(json.dumps(info, indent=2))
    return 0


def cmd_wait(args: argparse.Namespace) -> int:
    token = os.environ.get("APIFY_API_TOKEN", "").strip()
    if not token:
        print(json.dumps({"ok": False, "error": "APIFY_API_TOKEN environment variable is not set."}))
        return 1
    deadline = time.time() + int(args.max_wait)
    interval = max(5, int(args.interval))
    info = _get_run_status(token, args.run_id)
    while not info["isDone"] and time.time() < deadline:
        time.sleep(min(interval, max(1, int(deadline - time.time()))))
        info = _get_run_status(token, args.run_id)
    print(json.dumps(info, indent=2))
    return 0


def _save_json_atomic(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(path)


def _record_items_to_channel(
    channel_dir: Path,
    items: list[dict[str, Any]],
    *,
    run_id: str = "",
    usage_usd: float | None = None,
) -> dict[str, Any]:
    """Persist rendered run results into used_urls.json, recent_keywords.json, and daily_log.jsonl."""
    channel_dir.mkdir(parents=True, exist_ok=True)
    used_path = channel_dir / "used_urls.json"
    kw_path = channel_dir / "recent_keywords.json"
    log_path = channel_dir / "daily_log.jsonl"

    used_urls = _load_json_list(used_path)
    recent_kws = _load_json_list(kw_path)
    added_urls = 0
    added_kws = 0
    logged = 0

    for item in items:
        if not isinstance(item, dict):
            continue
        item_stage = str(item.get("stage") or "full").strip().lower()
        if item_stage in ("discover_only", "analyze_only"):
            continue

        urls_found: list[str] = []
        single_u = str(item.get("usedSourceUrl") or "").strip()
        if single_u:
            urls_found.append(single_u)
        for u in (item.get("usedSourceUrls") or []):
            su = str(u or "").strip()
            if su and su not in urls_found:
                urls_found.append(su)
        for u in urls_found:
            if u not in used_urls:
                used_urls.append(u)
                added_urls += 1

        kw = str(item.get("usedKeyword") or "").strip()
        if kw and not kw.startswith("channel:"):
            if kw in recent_kws:
                recent_kws.remove(kw)
            recent_kws.append(kw)
            added_kws += 1

        log_entry = {
            "date": time.strftime("%Y-%m-%d"),
            "at": int(time.time()),
            "runId": run_id or str(item.get("runId") or ""),
            "title": str(item.get("title") or ""),
            "preset": str(item.get("preset") or ""),
            "usedSourceUrl": single_u or (urls_found[0] if urls_found else ""),
            "usedSourceUrls": urls_found,
            "usedCreator": str(item.get("usedCreator") or ""),
            "usedKeyword": kw,
            "qcPassed": bool(item.get("qcPassed")),
            "usageTotalUsd": usage_usd,
        }
        with log_path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(log_entry, ensure_ascii=False) + "\n")
        logged += 1

    if added_urls or not used_path.exists():
        _save_json_atomic(used_path, used_urls[-500:])
    if added_kws or not kw_path.exists():
        _save_json_atomic(kw_path, recent_kws[-15:])

    return {
        "recorded": True,
        "addedUrls": added_urls,
        "addedKeywords": added_kws,
        "loggedEntries": logged,
    }


def cmd_fetch(args: argparse.Namespace) -> int:
    token = os.environ.get("APIFY_API_TOKEN", "").strip()
    if not token:
        print(json.dumps({"ok": False, "error": "APIFY_API_TOKEN environment variable is not set."}))
        return 1
    dataset_id = args.dataset_id
    usage_usd: float | None = args.usage_usd
    if not dataset_id and args.run_id:
        st = _get_run_status(token, args.run_id)
        dataset_id = st.get("datasetId", "")
        if usage_usd is None and st.get("usageTotalUsd") is not None:
            usage_usd = float(st["usageTotalUsd"])
    if not dataset_id:
        print(json.dumps({"ok": False, "error": "Provide --dataset-id or --run-id."}))
        return 1
    items = _http_json(
        f"https://api.apify.com/v2/datasets/{urllib.parse.quote(dataset_id)}/items",
        token=token,
        timeout=30,
    )
    out_obj: dict[str, Any] = {"ok": True, "datasetId": dataset_id, "count": len(items), "items": items}
    if args.channel_dir:
        out_obj["memoryUpdate"] = _record_items_to_channel(
            Path(args.channel_dir),
            items if isinstance(items, list) else [],
            run_id=args.run_id or "",
            usage_usd=usage_usd,
        )
    print(json.dumps(out_obj, indent=2))
    return 0


def cmd_record_run(args: argparse.Namespace) -> int:
    channel_dir = Path(args.channel_dir)
    if args.items_file:
        raw = json.loads(Path(args.items_file).read_text(encoding="utf-8"))
        items = raw.get("items") if isinstance(raw, dict) else raw
    else:
        urls = [u.strip() for u in (args.used_url or []) if u.strip()]
        items = [{
            "title": args.title or "",
            "preset": args.preset or "",
            "usedSourceUrl": urls[0] if urls else "",
            "usedSourceUrls": urls,
            "usedCreator": args.creator or "",
            "usedKeyword": args.keyword or "",
            "qcPassed": not args.qc_failed,
        }]
    summary = _record_items_to_channel(
        channel_dir,
        items if isinstance(items, list) else [],
        run_id=args.run_id or "",
        usage_usd=args.usage_usd,
    )
    print(json.dumps({"ok": True, **summary}, indent=2))
    return 0


def cmd_blacklist_creator(args: argparse.Namespace) -> int:
    channel_dir = Path(args.channel_dir)
    bl_path = channel_dir / "blacklisted_creators.json"
    items = _load_json_list(bl_path)
    added: list[str] = []
    for raw in args.creator:
        c = str(raw or "").strip()
        if c and c.lower() not in {x.lower() for x in items}:
            items.append(c)
            added.append(c)
    _save_json_atomic(bl_path, items)
    print(json.dumps({"ok": True, "added": added, "totalBlacklisted": len(items)}, indent=2))
    return 0


def cmd_check_env(_: argparse.Namespace) -> int:
    keys = [
        "APIFY_API_TOKEN",
        "GEMINI_API_KEY",
        "GEMINI_FALLBACK_API_KEYS",
        "GROQ_API_KEY",
        "PEXELS_API_KEY",
        "TELEGRAM_BOT_TOKEN",
        "TELEGRAM_CHAT_ID",
        "ZERNIO_API_KEY",
        "TEBAR_API_KEY",
        "INSIDE_LABS_USE_PRIVATE_IDS",
    ]
    status = {k: bool(os.environ.get(k, "").strip()) for k in keys}
    print(json.dumps({"ok": status["APIFY_API_TOKEN"] and status["GEMINI_API_KEY"], "env": status}, indent=2))
    return 0


def _social_provider_config(provider: str) -> tuple[str, str, str]:
    p = str(provider or "").strip().lower()
    if p == "zernio":
        return "zernio", "https://zernio.com/api/v1", os.environ.get("ZERNIO_API_KEY", "").strip()
    if p == "tebar":
        return "tebar", "https://api.tebar.app/v1", os.environ.get("TEBAR_API_KEY", "").strip()
    raise ValueError("Unsupported social provider. Use 'zernio' or 'tebar'.")


def cmd_social_accounts(args: argparse.Namespace) -> int:
    provider, base_url, api_key = _social_provider_config(args.provider)
    if not api_key:
        env_var = "ZERNIO_API_KEY" if provider == "zernio" else "TEBAR_API_KEY"
        print(json.dumps({"ok": False, "error": f"{env_var} environment variable is not set."}))
        return 1
    raw = _http_json(f"{base_url}/accounts", token=api_key, timeout=30)
    rows = raw.get("accounts") if isinstance(raw, dict) and "accounts" in raw else (raw.get("data") if isinstance(raw, dict) else raw)
    if not isinstance(rows, list):
        rows = []
    accounts = []
    for item in rows:
        if not isinstance(item, dict):
            continue
        accounts.append({
            "id": str(item.get("_id") or item.get("id") or item.get("accountId") or item.get("account_id") or ""),
            "platform": str(item.get("platform") or item.get("provider") or "").lower(),
            "username": str(item.get("username") or item.get("handle") or ""),
            "name": str(item.get("displayName") or item.get("name") or item.get("title") or ""),
        })
    print(json.dumps({"ok": True, "provider": provider, "count": len(accounts), "accounts": accounts}, indent=2))
    return 0


def _build_social_post_payload(
    provider: str,
    *,
    video_url: str,
    content: str,
    targets: list[str],
    scheduled_for: str = "",
    publish_now: bool = True,
) -> dict[str, Any]:
    clean_url = str(video_url or "").strip()
    if not clean_url.startswith(("http://", "https://")):
        raise ValueError("--video-url must be a valid public HTTPS video URL.")
    clean_targets = [str(t).strip() for t in (targets or []) if str(t).strip()]
    if not clean_targets:
        raise ValueError("Provide at least one --target (e.g. 'youtube:acc_123' for Zernio or 'a1_123' for Tebar).")

    if provider == "zernio":
        platforms = []
        for t in clean_targets:
            if ":" not in t:
                raise ValueError(f"Zernio target '{t}' must use 'platform:accountId' format (e.g. 'youtube:acc_xxx').")
            plat, acc_id = t.split(":", 1)
            platforms.append({"platform": plat.strip().lower(), "accountId": acc_id.strip()})
        body: dict[str, Any] = {
            "content": str(content or "").strip()[:2200],
            "mediaItems": [{"type": "video", "url": clean_url}],
            "platforms": platforms,
        }
        if scheduled_for:
            body["scheduledFor"] = scheduled_for.strip()
        else:
            body["publishNow"] = bool(publish_now)
        return body

    # Tebar
    tebar_targets = []
    for t in clean_targets:
        acc_id = t.split(":", 1)[1].strip() if ":" in t else t.strip()
        tebar_targets.append({"account_id": acc_id})
    body = {
        "content": str(content or "").strip()[:2200],
        "media_urls": [clean_url],
        "targets": tebar_targets,
    }
    if scheduled_for:
        body["scheduled_at"] = scheduled_for.strip()
    return body


def cmd_social_publish(args: argparse.Namespace) -> int:
    provider, base_url, api_key = _social_provider_config(args.provider)
    if not api_key and not args.dry_run:
        env_var = "ZERNIO_API_KEY" if provider == "zernio" else "TEBAR_API_KEY"
        print(json.dumps({"ok": False, "error": f"{env_var} environment variable is not set."}))
        return 1

    body = _build_social_post_payload(
        provider,
        video_url=args.video_url,
        content=args.content,
        targets=args.target,
        scheduled_for=args.scheduled_for or "",
        publish_now=not args.draft,
    )
    idemp = (args.idempotency_key or f"insidelabs-{uuid.uuid4().hex[:12]}").strip()
    url = f"{base_url}/posts"

    if args.dry_run:
        print(json.dumps({
            "ok": True,
            "dryRun": True,
            "provider": provider,
            "url": url,
            "idempotencyKey": idemp,
            "body": body,
        }, indent=2))
        return 0

    resp = _http_json(
        url,
        token=api_key,
        method="POST",
        payload=body,
        timeout=60,
        extra_headers={"Idempotency-Key": idemp},
    )
    print(json.dumps({"ok": True, "provider": provider, "idempotencyKey": idemp, "response": resp}, indent=2))
    return 0


def main() -> int:
    _load_dotenv_if_present()
    parser = argparse.ArgumentParser(description="Inside Labs Cloud Video Runner (Actors #14, #15, #16)")
    sub = parser.add_subparsers(dest="command", required=True)

    p_env = sub.add_parser("check-env", help="Verify required env vars are present (never prints values)")
    p_env.set_defaults(func=cmd_check_env)

    p_start = sub.add_parser("start", help="Start an Actor #14/#15/#16 run asynchronously")
    p_start.add_argument("--actor", required=True, help="14, 15, 16, or Apify actor slug/ID")
    p_start.add_argument("--config", help="Path to JSON payload file")
    p_start.add_argument("--payload-json", help="Inline JSON payload string")
    p_start.add_argument("--channel-dir", help="Optional local channel folder to auto-inject excludeUrls/Creators/Keywords")
    p_start.add_argument("--memory", type=int, default=0, help="Override memory MB (0 = actor-optimal default)")
    p_start.add_argument("--timeout", type=int, default=0, help="Override timeout secs (0 = actor-optimal default)")
    p_start.add_argument("--no-telegram", action="store_true", help="Disable auto-injecting Telegram delivery env vars")
    p_start.add_argument("--dry-run", action="store_true", help="Print redacted request without starting a cloud run")
    p_start.set_defaults(func=cmd_start)

    p_status = sub.add_parser("status", help="Check current run status in <1s")
    p_status.add_argument("--run-id", required=True)
    p_status.set_defaults(func=cmd_status)

    p_wait = sub.add_parser("wait", help="Poll run status cleanly up to --max-wait seconds (default 120s)")
    p_wait.add_argument("--run-id", required=True)
    p_wait.add_argument("--max-wait", type=int, default=120)
    p_wait.add_argument("--interval", type=int, default=20)
    p_wait.set_defaults(func=cmd_wait)

    p_fetch = sub.add_parser("fetch", help="Fetch finished dataset items and optionally auto-update local channel memory")
    p_fetch.add_argument("--dataset-id", default="")
    p_fetch.add_argument("--run-id", default="")
    p_fetch.add_argument("--channel-dir", default="", help="Auto-append rendered URLs/keywords/daily_log cleanly")
    p_fetch.add_argument("--usage-usd", type=float, default=None)
    p_fetch.set_defaults(func=cmd_fetch)

    p_rec = sub.add_parser("record-run", help="Record a completed run into local channel memory cleanly (no overwrite errors)")
    p_rec.add_argument("--channel-dir", required=True)
    p_rec.add_argument("--items-file", default="")
    p_rec.add_argument("--run-id", default="")
    p_rec.add_argument("--title", default="")
    p_rec.add_argument("--preset", default="")
    p_rec.add_argument("--used-url", action="append", default=[])
    p_rec.add_argument("--creator", default="")
    p_rec.add_argument("--keyword", default="")
    p_rec.add_argument("--usage-usd", type=float, default=None)
    p_rec.add_argument("--qc-failed", action="store_true")
    p_rec.set_defaults(func=cmd_record_run)

    p_bl = sub.add_parser("blacklist-creator", help="Add one or more creators to a channel's blacklisted_creators.json")
    p_bl.add_argument("--channel-dir", required=True)
    p_bl.add_argument("--creator", action="append", required=True)
    p_bl.set_defaults(func=cmd_blacklist_creator)

    p_sacc = sub.add_parser("social-accounts", help="List connected social accounts in Zernio or Tebar (optional BYOK auto-publish)")
    p_sacc.add_argument("--provider", required=True, choices=["zernio", "tebar"])
    p_sacc.set_defaults(func=cmd_social_accounts)

    p_spub = sub.add_parser("social-publish", help="Publish or schedule a QC-passed video URL to YT Shorts/TikTok/IG via Zernio or Tebar")
    p_spub.add_argument("--provider", required=True, choices=["zernio", "tebar"])
    p_spub.add_argument("--video-url", required=True)
    p_spub.add_argument("--content", required=True)
    p_spub.add_argument("--target", action="append", required=True, help="Zernio: 'youtube:acc_id' / 'tiktok:acc_id'; Tebar: 'account_id'")
    p_spub.add_argument("--scheduled-for", default="", help="Optional ISO-8601 timestamp (omit to publish immediately)")
    p_spub.add_argument("--idempotency-key", default="")
    p_spub.add_argument("--draft", action="store_true", help="Zernio only: create as draft instead of publishNow")
    p_spub.add_argument("--dry-run", action="store_true")
    p_spub.set_defaults(func=cmd_social_publish)

    args = parser.parse_args()
    try:
        return args.func(args)
    except Exception as exc:
        print(json.dumps({"ok": False, "error": str(exc)}))
        return 1


if __name__ == "__main__":
    sys.exit(main())
