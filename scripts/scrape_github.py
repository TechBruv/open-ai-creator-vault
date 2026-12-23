#!/usr/bin/env python3
"""Refresh live GitHub metadata (stars, forks, license, last push) for Open AI Creator Vault.

Works both locally (using `gh` CLI or `GITHUB_TOKEN`) and inside GitHub Actions.
"""

import csv
import json
import os
import subprocess
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG_JSON = ROOT / "data" / "catalog.json"
CATALOG_CSV = ROOT / "data" / "catalog.csv"


def fetch_repo_meta(full_name: str, token: str | None):
    url = f"https://api.github.com/repos/{full_name}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "open-ai-creator-vault-updater",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))
    # Fallback to gh CLI locally
    res = subprocess.run(["gh", "api", f"repos/{full_name}"], capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(res.stderr.strip())
    return json.loads(res.stdout)


def main():
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    with open(CATALOG_JSON, encoding="utf-8") as f:
        data = json.load(f)

    updated = []
    skipped = 0
    for r in data["repos"]:
        try:
            live = fetch_repo_meta(r["full_name"], token)
            if live.get("archived") or live.get("disabled"):
                skipped += 1
                continue
            r["stars"] = live.get("stargazers_count", r["stars"])
            r["forks"] = live.get("forks_count", r["forks"])
            r["size_kb"] = live.get("size", r["size_kb"])
            r["pushed_at"] = (live.get("pushed_at") or r["pushed_at"])[:10]
            r["description"] = (live.get("description") or r["description"]).strip()
            r["license"] = (live.get("license") or {}).get("spdx_id") or r["license"]
            r["language"] = live.get("language") or r["language"]
            r["topics"] = live.get("topics") or r["topics"]
            updated.append(r)
        except Exception as exc:
            print(f"[WARN] Could not refresh {r['full_name']}: {exc}", file=sys.stderr)
            updated.append(r)

    updated.sort(key=lambda x: x["stars"], reverse=True)
    data["generated_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    data["total_repos"] = len(updated)
    data["repos"] = updated

    with open(CATALOG_JSON, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    csv_fields = ["category", "full_name", "stars", "cost_tier", "license", "language", "pushed_at", "size_kb", "why_useful", "url", "clone_cmd"]
    with open(CATALOG_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=csv_fields)
        w.writeheader()
        for r in updated:
            w.writerow({k: r[k] for k in csv_fields})

    print(f"Refreshed {len(updated)} repositories ({skipped} archived skipped).")


if __name__ == "__main__":
    main()
