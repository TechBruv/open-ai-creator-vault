#!/usr/bin/env python3
"""On-demand downloader & searcher for Open AI Creator Vault."""

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT / "data" / "catalog.json"
DOWNLOAD_DIR = ROOT / "downloads"


def load_catalog():
    with open(CATALOG_PATH, encoding="utf-8") as f:
        return json.load(f)


def filter_repos(repos, category=None, cost=None, search=None, repo=None):
    out = repos
    if repo:
        target = repo.lower().strip()
        out = [r for r in out if r["full_name"].lower() == target or r["name"].lower() == target]
    if category:
        out = [r for r in out if r["category"] == category]
    if cost:
        out = [r for r in out if r["cost_tier"] == cost]
    if search:
        q = search.lower()
        out = [
            r for r in out
            if q in r["full_name"].lower()
            or q in r["description"].lower()
            or q in r["why_useful"].lower()
            or any(q in t.lower() for t in r.get("topics", []))
        ]
    return out


def clone_repo(r, dest_root: Path, full_history: bool = False):
    cat_dir = dest_root / r["category"]
    cat_dir.mkdir(parents=True, exist_ok=True)
    target = cat_dir / r["name"]
    if target.exists():
        print(f"[SKIP] Already downloaded: {target}")
        return True
    cmd = ["git", "clone"]
    if not full_history:
        cmd += ["--depth", "1"]
    cmd += [f"https://github.com/{r['full_name']}.git", str(target)]
    print(f"[CLONE] {r['full_name']} ({r['stars']}★, ~{r['size_kb']} KB) -> {target}")
    res = subprocess.run(cmd)
    return res.returncode == 0


def main():
    data = load_catalog()
    repos = data["repos"]
    valid_cats = [c["id"] for c in data["categories"]]
    valid_costs = list(data["cost_tiers"].keys())

    parser = argparse.ArgumentParser(
        description="Search and download verified open-source AI creator repositories on demand."
    )
    parser.add_argument("--list", action="store_true", help="List matching repositories without downloading")
    parser.add_argument("--repo", help="Download a single repository by owner/name or repo name")
    parser.add_argument("--category", choices=valid_cats, help="Filter by category")
    parser.add_argument("--cost", choices=valid_costs, help="Filter by cost tier")
    parser.add_argument("--search", help="Keyword filter across name, description, notes & topics")
    parser.add_argument("--limit", type=int, default=0, help="Limit number of repos to list/download")
    parser.add_argument("--all", action="store_true", help="Confirm downloading all matching repos")
    parser.add_argument("--full-history", action="store_true", help="Clone full git history instead of --depth 1")
    parser.add_argument("--out", default=str(DOWNLOAD_DIR), help="Target download folder (default: ./downloads)")

    args = parser.parse_args()
    matches = filter_repos(repos, args.category, args.cost, args.search, args.repo)
    if args.limit > 0:
        matches = matches[: args.limit]

    if not matches:
        print("No repositories matched your filters.")
        sys.exit(1)

    if args.list or (not args.repo and not args.category and not args.cost and not args.search and not args.all):
        print(f"Found {len(matches)} repositories:\n")
        for r in matches:
            print(f"  {r['stars']:>7}★ | {r['cost_tier']:<21} | {r['full_name']:<44} | {r['why_useful'][:70]}")
        print("\nTo download: python3 scripts/download.py --repo <owner/repo>  OR  --category <cat> --limit 5")
        return

    if len(matches) > 10 and not args.all and not args.limit:
        print(f"Matched {len(matches)} repositories. Pass --limit N or --all to confirm bulk download.")
        sys.exit(2)

    dest = Path(args.out)
    ok = 0
    for r in matches:
        if clone_repo(r, dest, full_history=args.full_history):
            ok += 1
    print(f"\nDone: {ok}/{len(matches)} repositories ready in {dest}")


if __name__ == "__main__":
    main()
