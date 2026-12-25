#!/usr/bin/env python3
"""Deep-vet batch-6 candidates: rules files, merge activity, README structure, auto-regen risk."""
import json
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
API = HERE / "api"
API.mkdir(exist_ok=True)

CUTOFF = datetime(2026, 11, 24, tzinfo=timezone.utc)  # last 30 days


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
            return e.code, {}
        except Exception:
            if attempt == 2:
                return 0, {}
            time.sleep(3)


def raw_file(repo, branch, path, out_name):
    url = f"https://raw.githubusercontent.com/{repo}/{branch}/{path}"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            raw = r.read()
            code = r.status
    except urllib.error.HTTPError as e:
        raw, code = b"", e.code
    except Exception as e:
        raw, code = str(e)[:100].encode(), 0
    (API / out_name).write_bytes(raw)
    return code, raw.decode("utf-8", "replace")


CANDIDATES = [
    "eudk/awesome-ai-tools",
    "Sagargupta16/awesome-mcp-servers",
    "Zijian-Ni/awesome-ai-agents-2026",
    "RomeroYang/free-llm-api-deals",
    "xioanchin/awesome-launch-platforms",
    "Kashan-2912/awesome-free-ai-credits",
    "yanstu/awesome-free-ai-cloud-deals",
    "alexxcastle/awesome-free-ai-deals",
    "dr-mushtaq/Awesome-AI-Tools-Resources",
    "LUCAS-LYX025/aitool-remix",
]

for repo in CANDIDATES:
    slug = repo.replace("/", "_")
    print(f"\n===== {repo} =====")
    st, d = gh(f"/repos/{repo}", f"vet-repo-{slug}.json")
    if st != 200:
        print(f"  repo HTTP {st}")
        continue
    branch = d.get("default_branch", "main")
    print(f"  {d['stargazers_count']}★ push={d['pushed_at'][:10]} default={branch} open_issues={d['open_issues_count']} archived={d['archived']}")

    # merged PRs in last 30 days
    st, pulls = gh(f"/repos/{repo}/pulls?state=closed&sort=updated&direction=desc&per_page=40", f"vet-pulls-{slug}.json")
    merged_recent = []
    if st == 200:
        for p in pulls:
            if p.get("merged_at"):
                m = datetime.fromisoformat(p["merged_at"].replace("Z", "+00:00"))
                if m >= CUTOFF:
                    merged_recent.append((p["number"], p["title"][:70], p["merged_at"][:10], (p.get("user") or {}).get("login")))
    total_shown = len(pulls) if st == 200 else 0
    print(f"  closed-pulls(shown)={total_shown} merged-last30d={len(merged_recent)}")
    for m in merged_recent[:8]:
        print(f"    #{m[0]} [{m[2]}] {m[1]} (by {m[3]})")

    # rules files
    for path, tag in [("CONTRIBUTING.md", "contrib"), ("CLAUDE.md", "claude"), ("AGENTS.md", "agents"), ("contributing.md", "contrib_lc")]:
        code, text = raw_file(repo, branch, path, f"vet-{tag}-{slug}.md")
        if code == 200:
            head = text[:400].replace("\n", " ")[:300]
            print(f"  {path}: EXISTS | {head}")

    # README structure probe
    code, readme = raw_file(repo, branch, "README.md", f"vet-readme-{slug}.md")
    if code == 200:
        lines = readme.splitlines()
        print(f"  README: {len(lines)} lines, {len(readme)} bytes")
        # section headers
        heads = [l.strip() for l in lines if l.strip().startswith("#")][:40]
        print("  headers:", " | ".join(h[:38] for h in heads[:18]))
        # free/resources/credits related sections
        for kw in ["free", "Free", "resource", "Resource", "credit", "directory", "Directory", "contribut", "Contribut", "PR"]:
            hit = [l.strip()[:110] for l in lines if kw in l][:3]
            if hit and kw in ("Free", "free", "credit", "Contribut"):
                for h in hit[:2]:
                    print(f"    [{kw}] {h}")
        # tokenmost duplicate check
        print("  tokenmost hits:", readme.count("tokenmost"))
        # auto-regen markers
        for marker in ["<!-- AUTO", "auto-generated", "AUTO-GENERATED", "DO NOT EDIT", "generated file", "<!-- generated"]:
            if marker in readme:
                print(f"  !! auto marker: {marker}")
    else:
        print(f"  README HTTP {code}")
    time.sleep(0.5)
