"""Render README.md from README.template.md with live star counts and merged pull requests.

Usage: GITHUB_TOKEN=... python scripts/update.py
"""
from __future__ import annotations

import datetime as dt
import json
import os
import re
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

from banner import scope

ROOT = Path(__file__).resolve().parent.parent
USER = "DU8866-nice"
API = "https://api.github.com"


def get(path: str) -> dict:
    req = urllib.request.Request(API + path, headers={"Accept": "application/vnd.github+json", "User-Agent": USER})
    if token := os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def search_issues(query: str) -> list[dict]:
    items, page = [], 1
    while True:
        data = get(f"/search/issues?q={urllib.parse.quote(query)}&sort=created&order=desc&per_page=100&page={page}")
        items += data["items"]
        if len(items) >= data["total_count"] or not data["items"]:
            return items
        page += 1


def repo_stars(names: list[str]) -> dict[str, int]:
    """Look repos up through the search API, a few per request."""
    stars = {}
    for i in range(0, len(names), 6):
        q = " ".join(f"repo:{n}" for n in names[i:i + 6])
        for r in get(f"/search/repositories?q={urllib.parse.quote(q)}&per_page=20")["items"]:
            stars[r["full_name"].lower()] = r["stargazers_count"]
    return stars


def own_stars() -> int:
    data = get(f"/search/repositories?q={urllib.parse.quote(f'user:{USER} fork:false')}&per_page=100")
    return sum(r["stargazers_count"] for r in data["items"])


def fmt(n: int) -> str:
    return f"{n / 1000:.1f}k".replace(".0k", "k") if n >= 1000 else str(n)


def main():
    template = (ROOT / "README.template.md").read_text(encoding="utf-8")
    own = re.findall(r"\{\{stars:([\w.-]+/[\w.-]+)\}\}", template)

    merged = search_issues(f"author:{USER} is:pr is:merged -user:{USER}")
    open_count = len(search_issues(f"author:{USER} is:pr is:open -user:{USER}"))
    by_repo = defaultdict(list)
    for pr in merged:
        by_repo[pr["repository_url"].split("/repos/")[1]].append(pr)

    stars = repo_stars(sorted(set(own) | set(by_repo)))
    # Own repos: leave the cell empty until a repo has stars.
    out = re.sub(r"\{\{stars:([\w.-]+/[\w.-]+)\}\}", lambda m: fmt(stars.get(m.group(1).lower(), 0)) if stars.get(m.group(1).lower()) else "", template)

    rows = ["| 项目 · Project | ⭐ | 合并的 PR · Merged | 最近一个 · Latest |", "| --- | --: | --- | --- |"]
    for repo, prs in sorted(by_repo.items(), key=lambda kv: -stars.get(kv[0].lower(), 0)):
        prs.sort(key=lambda p: p["pull_request"]["merged_at"], reverse=True)
        links = " ".join(f'[#{p["number"]}]({p["html_url"]})' for p in prs)
        title = prs[0]["title"].replace("|", "\\|")
        rows.append(f"| [{repo}](https://github.com/{repo}) | {fmt(stars.get(repo.lower(), 0))} | {links} | {title} |")
    summary = (f"在 **{len(by_repo)} 个项目**里合并了 **{len(merged)} 个 PR**，另有 {open_count} 个在审核中。\n\n"
               f"{len(merged)} merged pull requests in {len(by_repo)} projects, {open_count} more in review.")
    out = (out.replace("{{contrib_summary}}", summary)
              .replace("{{contrib_table}}", "\n".join(rows))
              .replace("{{updated}}", dt.date.today().isoformat())
              .replace("{{merged}}", str(len(merged)))
              .replace("{{projects}}", str(len(by_repo))))
    (ROOT / "README.md").write_text(out, encoding="utf-8")
    svg = scope({"merged": len(merged), "projects": len(by_repo), "stars": own_stars()})
    (ROOT / "assets" / "scope.svg").write_text(svg, encoding="utf-8")
    print(f"README.md: {len(merged)} merged PRs in {len(by_repo)} projects, {open_count} open")


if __name__ == "__main__":
    main()
