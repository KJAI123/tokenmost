#!/usr/bin/env python3
"""2026-12-24 batch-6 scouting: GitHub search + candidate quick-vetting.

Searches new keyword families (no overlap with rounds 2/3/12-16), prints a
shortlist table. Also re-checks deferred repos' merge activity.
Token via git credential fill (in-process only).
"""
import json
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
API = HERE / "api"
API.mkdir(exist_ok=True)


def token():
    r = subprocess.run(["git", "credential", "fill"],
                       input="protocol=https\nhost=github.com\n\n",
                       capture_output=True, text=True)
    for line in r.stdout.splitlines():
        if line.startswith("password="):
            return line[len("password="):]
    return None


TOKEN = token()
UA = "tokenmost-ops"
seen = set()


def gh(path, out_name=None):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": UA}
    if TOKEN:
        headers["Authorization"] = "Bearer " + TOKEN
    req = urllib.request.Request("https://api.github.com" + path, headers=headers)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                raw = r.read().decode("utf-8")
            if out_name:
                (API / out_name).write_text(raw, encoding="utf-8")
            return r.status, json.loads(raw)
        except urllib.error.HTTPError as e:
            if e.code in (403, 429):
                time.sleep(5)
                continue
            return e.code, {}
        except Exception:
            if attempt == 2:
                return 0, {}
            time.sleep(3)


SEARCHES = [
    # new families (not used in prior rounds)
    "awesome+ai+deals+in%3Aname",
    "free+ai+freebies+in%3Aname",
    "ai+starter+credits",
    "awesome+ai+resources+list",
    "free+ai+quota",
    "AI+%E8%96%85%E7%BE%8A%E6%AF%9B",          # AI 薅羊毛
    "free+llm+credits+list",
    "awesome+ai+tools+2026",
]

print("== searches ==")
for q in SEARCHES:
    st, data = gh(f"/search/repositories?q={q}&sort=updated&order=desc&per_page=12", f"search-{q[:24].replace('%','')}.json")
    if st != 200:
        print(f"  [{q}] HTTP {st}", file=sys.stderr)
        time.sleep(2)
        continue
    items = data.get("items", [])
    print(f"  [{q}] total={data.get('total_count')} shown={len(items)}")
    for it in items:
        full = it["full_name"]
        if full in seen:
            continue
        seen.add(full)
        print(f"    {it['stargazers_count']:>6}★ push={it['pushed_at'][:10]} {full} | {(it.get('description') or '')[:90]}")
    time.sleep(6)  # search API: 30 req/min authenticated

print("\n== deferred re-checks ==")
DEFERRED = [
    ("abbosaliboev/free-ai-bible", "README weekly-update risk"),
    ("avinash201199/awesome-startup-credits", "wait for merges to resume"),
    ("wsxiaoys/awesome-ai-coding", "Datasets section, zero merges"),
    ("0voice/awesome-ai-tools", "zero merges, stalled"),
    ("filipecalegario/awesome-vibe-coding", "zero merges"),
    ("aishwaryanr/awesome-generative-ai-guide", "zero merges"),
    ("dipakkr/AI-Resources", "stalled"),
    ("e-tornike/awesome-ai-tooling", "check"),
    ("awesome-free-ai", "check name family"),
]
for repo, note in DEFERRED:
    st, d = gh(f"/repos/{repo}", f"repo-{repo.replace('/', '_')}.json")
    if st == 200:
        print(f"  {repo}: {d['stargazers_count']}★ push={d['pushed_at'][:10]} archived={d['archived']} | {note}")
    else:
        print(f"  {repo}: HTTP {st} | {note}")
    time.sleep(0.4)
