#!/usr/bin/env python3
"""Inside Labs B2B Lead & Social Finder Runner (Actors #1-#13) — Zero-Dependency CLI.

Runs any of Inside Labs' 13 live no-login Apify Actors asynchronously, polls safely,
exports clean CSV/JSON spreadsheets, and optionally delivers results to Telegram.
Never prints or echoes raw API tokens.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

ACTORS: dict[str, dict[str, str]] = {
    "1":  {"slug": "insideai~google-maps-email-scraper",      "family": "gmaps",       "label": "Google Maps Business & Email Finder"},
    "2":  {"slug": "insideai~deep-website-email-extractor",   "family": "website",     "label": "Deep Website Email Extractor"},
    "3":  {"slug": "insideai~social-media-email-finder",      "family": "email_kw",    "platform": "LinkedIn",  "label": "All-in-One 6-Platform Social Email Finder"},
    "4":  {"slug": "insideai~tiktok-instagram-fast-scraper",  "family": "fast_social", "platform": "tiktok",    "action": "search_videos", "label": "TikTok & Instagram Trend Finder"},
    "5":  {"slug": "insideai~linkedin-b2b-email-finder",      "family": "email_kw",    "platform": "LinkedIn",  "label": "LinkedIn B2B Email Finder (No-Login)"},
    "6":  {"slug": "insideai~instagram-email-scraper",        "family": "email_kw",    "platform": "Instagram", "label": "Instagram Email Finder (No-Login)"},
    "7":  {"slug": "insideai~youtube-channel-email-scraper",  "family": "email_kw",    "platform": "YouTube",   "label": "YouTube Channel Email Finder"},
    "8":  {"slug": "insideai~tiktok-comments-fast-scraper",   "family": "fast_social", "platform": "tiktok",    "action": "comments", "label": "TikTok Comments & Insights Finder"},
    "9":  {"slug": "insideai~instagram-profile-fast-scraper", "family": "fast_social", "platform": "instagram", "action": "profile",  "label": "Instagram Profile Insights Finder"},
    "10": {"slug": "insideai~google-maps-deep-email-combo",   "family": "gmaps_combo", "label": "Google Maps + Deep Website Email Combo"},
    "11": {"slug": "insideai~twitter-x-email-scraper",        "family": "email_kw",    "platform": "Twitter",   "label": "X / Twitter Email Finder (No-Login)"},
    "12": {"slug": "insideai~tiktok-email-scraper",           "family": "email_kw",    "platform": "TikTok",    "label": "TikTok Email Finder (No-Login)"},
    "13": {"slug": "insideai~facebook-email-scraper",         "family": "email_kw",    "platform": "Facebook",  "label": "Facebook Page Email Finder"},
}

DONE_STATUSES = {"SUCCEEDED", "FAILED", "ABORTED", "TIMED-OUT"}


def _load_dotenv() -> None:
    p = Path(__file__).resolve()
    candidates = [Path.cwd() / ".env"]
    for idx in (1, 2, 3):
        if len(p.parents) > idx:
            candidates.append(p.parents[idx] / ".env")
    for env_file in candidates:
        if not env_file.is_file():
            continue
        try:
            for raw in env_file.read_text(encoding="utf-8", errors="ignore").splitlines():
                line = raw.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                k = k.strip()
                v = v.strip().strip('"').strip("'")
                if k and k not in os.environ and v:
                    os.environ[k] = v
        except OSError:
            continue


def _resolve_actor(raw: str) -> tuple[str, dict[str, str]]:
    key = str(raw or "10").strip().lstrip("#")
    if key in ACTORS:
        return key, ACTORS[key]
    norm = key.lower().replace("/", "~")
    for num, meta in ACTORS.items():
        if meta["slug"] == norm or meta["slug"].endswith("~" + norm):
            return num, meta
    raise SystemExit(f"Unknown actor '{raw}'. Run 'list' to see valid actors 1-13.")


def _http_json(url: str, token: str, method: str = "GET", payload: Any = None, timeout: int = 30) -> Any:
    headers = {"Authorization": f"Bearer {token}", "Accept": "application/json"}
    data = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")[:400]
        raise RuntimeError(f"Apify HTTP {exc.code}: {body}") from exc


def _split_items(val: str) -> list[str]:
    return [x.strip() for x in re.split(r"[\r\n,;]+", str(val or "")) if x.strip()]


def _build_payload(meta: dict[str, str], args: argparse.Namespace) -> dict[str, Any]:
    fam = meta["family"]
    items = _split_items(args.query)
    max_results = max(1, int(args.max_results))

    if fam in ("gmaps", "gmaps_combo"):
        payload: dict[str, Any] = {
            "queries": items or ["specialty coffee shop in austin"],
            "maxDepth": max(1, int(args.max_depth)),
            "lang": args.lang or "en",
            "extractEmails": True,
        }
        if fam == "gmaps_combo":
            payload["deepSubpageCrawl"] = True
    elif fam == "website":
        payload = {
            "urls": items or ["https://example.com"],
            "mode": "auto",
            "followSubpages": True,
            "maxSubpages": 5,
            "onlyWithEmails": False,
        }
    elif fam == "email_kw":
        payload = {
            "keyword": args.query.strip() or "founder",
            "platform": args.platform or meta.get("platform", "LinkedIn"),
            "location": args.location.strip() or "usa",
            "maxResults": max_results,
            "companyOnly": False,
            "verifyEmails": True,
        }
    else:
        action = args.action or meta.get("action", "search_videos")
        clean_targets = []
        for t in items or ["coffee"]:
            if action == "comments":
                m = re.search(r"/video/(\d+)", t)
                clean_targets.append(m.group(1) if m else t)
            elif action == "profile":
                clean_targets.append(t.lstrip("@"))
            else:
                clean_targets.append(t)
        payload = {
            "platform": args.platform or meta.get("platform", "tiktok"),
            "action": action,
            "targets": clean_targets,
            "count": max_results,
            "proxyConfiguration": {
                "useApifyProxy": True,
                "apifyProxyGroups": ["RESIDENTIAL"],
            },
        }

    if args.overrides_json:
        extra = json.loads(args.overrides_json)
        if isinstance(extra, dict):
            payload.update(extra)
    return payload


def _require_token() -> str:
    tok = os.environ.get("APIFY_API_TOKEN", "").strip()
    if not tok:
        raise SystemExit("Missing APIFY_API_TOKEN. Get a free $5/mo token at https://apify.com/insideai")
    return tok


def cmd_check_env(_: argparse.Namespace) -> None:
    report = {
        "APIFY_API_TOKEN": "SET" if os.environ.get("APIFY_API_TOKEN", "").strip() else "MISSING (required — free $5/mo at https://apify.com/insideai)",
        "TELEGRAM_BOT_TOKEN": "SET" if os.environ.get("TELEGRAM_BOT_TOKEN", "").strip() else "OPTIONAL",
        "TELEGRAM_CHAT_ID": "SET" if os.environ.get("TELEGRAM_CHAT_ID", "").strip() else "OPTIONAL",
    }
    print(json.dumps(report, indent=2))


def cmd_list(_: argparse.Namespace) -> None:
    rows = [{"number": int(k), "slug": v["slug"].replace("~", "/"), "name": v["label"]} for k, v in ACTORS.items()]
    print(json.dumps(rows, indent=2))


def cmd_start(args: argparse.Namespace) -> None:
    token = _require_token()
    num, meta = _resolve_actor(args.actor)
    payload = _build_payload(meta, args)
    url = f"https://api.apify.com/v2/acts/{meta['slug']}/runs"
    res = _http_json(url, token, method="POST", payload=payload)
    data = res.get("data", {})
    out = {
        "actorNumber": int(num),
        "actorSlug": meta["slug"].replace("~", "/"),
        "runId": data.get("id"),
        "status": data.get("status"),
        "datasetId": data.get("defaultDatasetId"),
        "consoleUrl": f"https://console.apify.com/actors/runs/{data.get('id')}",
    }
    print(json.dumps(out, indent=2))


def cmd_status(args: argparse.Namespace) -> None:
    token = _require_token()
    res = _http_json(f"https://api.apify.com/v2/actor-runs/{args.run_id}", token)
    data = res.get("data", {})
    print(json.dumps({
        "runId": data.get("id"),
        "status": data.get("status"),
        "datasetId": data.get("defaultDatasetId"),
        "usageTotalUsd": data.get("usageTotalUsd"),
    }, indent=2))


def cmd_wait(args: argparse.Namespace) -> None:
    token = _require_token()
    deadline = time.time() + max(10, int(args.max_wait))
    last: dict[str, Any] = {}
    while True:
        res = _http_json(f"https://api.apify.com/v2/actor-runs/{args.run_id}", token)
        last = res.get("data", {})
        status = str(last.get("status", "")).upper()
        if status in DONE_STATUSES or time.time() >= deadline:
            break
        time.sleep(max(3, int(args.poll_interval)))
    print(json.dumps({
        "runId": last.get("id"),
        "status": last.get("status"),
        "datasetId": last.get("defaultDatasetId"),
        "usageTotalUsd": last.get("usageTotalUsd"),
    }, indent=2))


def _flatten(item: dict[str, Any]) -> dict[str, str]:
    flat: dict[str, str] = {}
    for k, v in item.items():
        if v is None:
            flat[k] = ""
        elif isinstance(v, (list, tuple)):
            flat[k] = "; ".join(str(x) for x in v)
        elif isinstance(v, dict):
            flat[k] = json.dumps(v, ensure_ascii=False)
        else:
            flat[k] = str(v)
    return flat


def cmd_fetch(args: argparse.Namespace) -> None:
    token = _require_token()
    run_res = _http_json(f"https://api.apify.com/v2/actor-runs/{args.run_id}", token)
    run_data = run_res.get("data", {})
    dataset_id = run_data.get("defaultDatasetId")
    if not dataset_id:
        raise SystemExit("Run has no defaultDatasetId.")
    items = _http_json(f"https://api.apify.com/v2/datasets/{dataset_id}/items?clean=true&format=json", token)
    if not isinstance(items, list):
        items = []

    saved_csv = None
    if args.csv:
        out_path = Path(args.csv).resolve()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        flat_rows = [_flatten(x) for x in items if isinstance(x, dict)]
        fieldnames: list[str] = []
        for row in flat_rows:
            for col in row.keys():
                if col not in fieldnames:
                    fieldnames.append(col)
        with out_path.open("w", newline="", encoding="utf-8-sig") as f:
            if fieldnames:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(flat_rows)
        saved_csv = str(out_path)

    if args.json_out:
        jp = Path(args.json_out).resolve()
        jp.parent.mkdir(parents=True, exist_ok=True)
        jp.write_text(json.dumps(items, indent=2, ensure_ascii=False), encoding="utf-8")

    email_count = sum(1 for x in items if isinstance(x, dict) and (x.get("email") or x.get("emails")))
    print(json.dumps({
        "runId": args.run_id,
        "status": run_data.get("status"),
        "totalRows": len(items),
        "rowsWithEmails": email_count,
        "csvPath": saved_csv,
        "preview": items[:5],
    }, indent=2, ensure_ascii=False))


def main() -> None:
    _load_dotenv()
    parser = argparse.ArgumentParser(description="Inside Labs B2B Lead & Social Finder Runner (Actors #1-#13)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("check-env", help="Safely verify required environment variables without printing secrets")
    sub.add_parser("list", help="List all 13 live Inside Labs B2B & Social Actors")

    p_start = sub.add_parser("start", help="Start an actor run asynchronously")
    p_start.add_argument("--actor", required=True, help="Actor number (1-13) or slug")
    p_start.add_argument("--query", required=True, help="Search query, keyword, URL(s), or username(s)")
    p_start.add_argument("--location", default="", help="City or country for email finder actors")
    p_start.add_argument("--platform", default="", help="Optional platform override (LinkedIn, Instagram, TikTok, etc.)")
    p_start.add_argument("--action", default="", help="Optional action override for fast social actors")
    p_start.add_argument("--max-results", type=int, default=20, help="Target result count (default: 20)")
    p_start.add_argument("--max-depth", type=int, default=2, help="Google Maps scroll depth (default: 2)")
    p_start.add_argument("--lang", default="en", help="Language code for Google Maps (default: en)")
    p_start.add_argument("--overrides-json", default="", help="Optional JSON object for extra actor parameters")

    p_status = sub.add_parser("status", help="Check run status")
    p_status.add_argument("--run-id", required=True)

    p_wait = sub.add_parser("wait", help="Poll until the run finishes or max-wait elapses")
    p_wait.add_argument("--run-id", required=True)
    p_wait.add_argument("--max-wait", type=int, default=180)
    p_wait.add_argument("--poll-interval", type=int, default=8)

    p_fetch = sub.add_parser("fetch", help="Fetch dataset rows and optionally export CSV/JSON")
    p_fetch.add_argument("--run-id", required=True)
    p_fetch.add_argument("--csv", default="", help="Output CSV path (Excel-friendly UTF-8 BOM)")
    p_fetch.add_argument("--json-out", default="", help="Optional output JSON path")

    args = parser.parse_args()
    handlers = {
        "check-env": cmd_check_env,
        "list": cmd_list,
        "start": cmd_start,
        "status": cmd_status,
        "wait": cmd_wait,
        "fetch": cmd_fetch,
    }
    handlers[args.cmd](args)


if __name__ == "__main__":
    main()
