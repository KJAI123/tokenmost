#!/usr/bin/env python3
"""2026-12-24 patrol: batch-6 round-check of in-flight PRs/issues + live positions.

Read-only. Token via `git credential fill` (in-process, never printed/logged).
Raw evidence -> api/. Compact summary -> stdout (also saved to patrol_summary.json).
"""
import json
import ssl
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
API = HERE / "api"
API.mkdir(exist_ok=True)

# ---- in-flight items (PRs) ----
PRS = [
    ("mahonzhan", "mahonzhan/awesome-coding-plan", 44),
    ("aicatalog", "mehmetkahya0/AI-Catalog", 205),
    ("freeaitools_md", "mdruhulkuddus/awesome-free-ai-tools", 83),
    ("freemodels", "12britz/awesome-free-models", 98),
    ("shaikhwarsi", "ShaikhWarsi/free-ai-tools", 136),
    ("aidirectories", "best-of-ai/ai-directories", 527),
    ("awesomeaitools", "mahseema/awesome-ai-tools", 2827),
    ("freestuffdev", "hilmanski/freeStuffDev", 2333),
    ("chid", "chid/awesome-free-ai", 19),
    ("afd", "ai-for-developers/awesome-ai-coding-tools", 1594),
    ("howardpen", "howardpen9/awesome-ai-api-proxy", 312),
    ("startupdeals", "DobroslavRadosavljevic/awesome-startup-deals", 17),
    ("taishii", "taishi-i/awesome-ChatGPT-repositories", 451),
    ("wangrongsheng", "WangRongsheng/awesome-LLM-resources", 450),
    ("freedevtools", "pnnnhan99/awesome-free-dev-tools", 99),
]
# ---- in-flight issues ----
ISSUES = [
    ("aicodingwelfare", "panxunying/ai-coding-welfare", 63),
    ("ruanyfweekly", "ruanyf/weekly", 14427),
]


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


def gh(path, out_name):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": UA}
    if TOKEN:
        headers["Authorization"] = "Bearer " + TOKEN
    raw, code = "", 0
    for attempt in range(4):
        req = urllib.request.Request("https://api.github.com" + path, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                raw = r.read().decode("utf-8")
                code = r.status
            break
        except urllib.error.HTTPError as e:
            raw = e.read().decode("utf-8", "replace")
            code = e.code
            break
        except (urllib.error.URLError, OSError, ssl.SSLError) as e:
            if attempt == 3:
                raw = json.dumps({"_network_error": str(e)[:200]})
                code = 0
            else:
                time.sleep(3 * (attempt + 1))
    (API / out_name).write_text(raw, encoding="utf-8")
    try:
        return code, json.loads(raw)
    except Exception:
        return code, {}


def raw_github(url, out_name):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            raw = r.read()
            code = r.status
    except urllib.error.HTTPError as e:
        raw, code = e.read(), e.code
    except (urllib.error.URLError, OSError, ssl.SSLError) as e:
        raw, code = str(e)[:200].encode(), 0
    (API / out_name).write_bytes(raw)
    return code, raw


def summarize_pr(rec, pr):
    rec["pr"] = {
        "state": pr.get("state"),
        "merged": pr.get("merged"),
        "merged_at": pr.get("merged_at"),
        "merged_by": (pr.get("merged_by") or {}).get("login"),
        "head_sha": (pr.get("head") or {}).get("sha"),
        "head_label": (pr.get("head") or {}).get("label"),
        "base_ref": (pr.get("base") or {}).get("ref"),
        "title": pr.get("title"),
        "created_at": pr.get("created_at"),
        "updated_at": pr.get("updated_at"),
        "closed_at": pr.get("closed_at"),
        "comments": pr.get("comments"),
        "review_comments": pr.get("review_comments"),
        "mergeable": pr.get("mergeable"),
        "mergeable_state": pr.get("mergeable_state"),
        "draft": pr.get("draft"),
    }


def main():
    out = {}
    calls = 0

    for slug, repo, num in PRS:
        rec = {"repo": repo, "num": num, "kind": "pr"}
        st, pr = gh(f"/repos/{repo}/pulls/{num}", f"pr-{slug}.json")
        calls += 1
        rec["pr_status"] = st
        if st == 200:
            summarize_pr(rec, pr)
        else:
            rec["pr_error"] = str(pr)[:150]
        time.sleep(0.35)

        st, cmts = gh(f"/repos/{repo}/issues/{num}/comments", f"comments-{slug}.json")
        calls += 1
        rec["comments"] = [
            {"user": (c.get("user") or {}).get("login"),
             "created_at": c.get("created_at"),
             "body_head": (c.get("body") or "")[:300]}
            for c in (cmts if isinstance(cmts, list) else [])
        ] if st == 200 else [{"_err": st}]
        time.sleep(0.35)

        st, revs = gh(f"/repos/{repo}/pulls/{num}/reviews", f"reviews-{slug}.json")
        calls += 1
        rec["reviews"] = [
            {"user": (r.get("user") or {}).get("login"),
             "state": r.get("state"),
             "submitted_at": r.get("submitted_at"),
             "body_head": (r.get("body") or "")[:300]}
            for r in (revs if isinstance(revs, list) else [])
        ] if st == 200 else [{"_err": st}]
        time.sleep(0.35)
        out[slug] = rec
        state = rec.get("pr", {}).get("state", "?")
        merged = rec.get("pr", {}).get("merged")
        print(f"PR {repo}#{num}: state={state} merged={merged} "
              f"comments={len(rec['comments']) if isinstance(rec['comments'], list) else '?'} "
              f"reviews={len(rec['reviews']) if isinstance(rec['reviews'], list) else '?'}", file=sys.stderr)

    for slug, repo, num in ISSUES:
        rec = {"repo": repo, "num": num, "kind": "issue"}
        st, iss = gh(f"/repos/{repo}/issues/{num}", f"issue-{slug}.json")
        calls += 1
        rec["issue_status"] = st
        if st == 200:
            rec["issue"] = {"state": iss.get("state"),
                            "title": iss.get("title"),
                            "created_at": iss.get("created_at"),
                            "updated_at": iss.get("updated_at"),
                            "comments": iss.get("comments"),
                            "state_reason": iss.get("state_reason"),
                            "closed_at": iss.get("closed_at")}
        time.sleep(0.35)
        st, cmts = gh(f"/repos/{repo}/issues/{num}/comments", f"comments-{slug}.json")
        calls += 1
        rec["comment_list"] = [
            {"user": (c.get("user") or {}).get("login"),
             "created_at": c.get("created_at"),
             "body_head": (c.get("body") or "")[:300]}
            for c in (cmts if isinstance(cmts, list) else [])
        ] if st == 200 else [{"_err": st}]
        time.sleep(0.35)
        out[slug] = rec
        print(f"ISSUE {repo}#{num}: state={rec.get('issue', {}).get('state', '?')} "
              f"comments={rec.get('issue', {}).get('comments', '?')}", file=sys.stderr)

    # ---- merged-position live checks via raw.githubusercontent.com (no API quota) ----
    live = {}

    def grep_check(key, url, out_name, needles):
        code, raw = raw_github(url, out_name)
        text = raw.decode("utf-8", "replace")
        hits = {}
        for n in needles:
            hits[n] = text.count(n)
            # capture first line containing needle
            if hits[n]:
                for line in text.splitlines():
                    if n in line:
                        hits[n + "_line"] = line.strip()[:260]
                        break
        live[key] = {"url": url, "http": code, "bytes": len(raw), "hits": hits}
        print(f"LIVE {key}: http={code} bytes={len(raw)} hits={ {k: v for k, v in hits.items() if not k.endswith('_line')} }", file=sys.stderr)
        return code, text

    # 1. ai-megalist #81 (README row + tools/tokenmost.md)
    grep_check("aimegalist_readme", "https://raw.githubusercontent.com/IrtezaAsadRizvi/ai-megalist/main/README.md",
               "live-aimegalist-readme.md", ["tools/tokenmost.md", "TokenMost"])
    grep_check("aimegalist_toolspage", "https://raw.githubusercontent.com/IrtezaAsadRizvi/ai-megalist/main/tools/tokenmost.md",
               "live-aimegalist-tokenmost.md", ["tokenmost.com"])
    # 2. awesome-ai-coding #171
    grep_check("awesomaicoding_readme", "https://raw.githubusercontent.com/dalisoft/awesome-ai-coding/main/README.md",
               "live-awesome-ai-coding-readme.md", ["tokenmost.com/en.html", "TokenMost"])
    # 3. cssmagic/Awesome-AI #80 (both languages)
    grep_check("cssmagic_readme_en", "https://raw.githubusercontent.com/cssmagic/Awesome-AI/master/README.md",
               "live-cssmagic-readme.md", ["tokenmost.com/en.html"])
    grep_check("cssmagic_readme_zh", "https://raw.githubusercontent.com/cssmagic/Awesome-AI/master/README.zh.md",
               "live-cssmagic-readme-zh.md", ["tokenmost.com"])
    # 4. wool-gathering #1 (auto-updated daily -> regen risk)
    grep_check("woolgathering_readme", "https://raw.githubusercontent.com/jiuyuan233/wool-gathering/main/README.md",
               "live-woolgathering-readme.md", ["KJAI123/tokenmost", "KJAI123/free-ai-tokens", "tokenmost.com"])
    # 5. NoCost #56
    grep_check("nocost_toolsjson", "https://raw.githubusercontent.com/Darkmintis/NoCost/main/tools.json",
               "live-nocost-tools.json", ["tokenmost.com/en.html"])
    # 6. starter-pack #64
    grep_check("starterpack_readme", "https://raw.githubusercontent.com/DMS-Menula/developer-starter-pack-2027/main/README.md",
               "live-starterpack-readme.md", ["tokenmost.com/en.html"])
    out["_live"] = live

    # ---- taishi-i develop branch state (#451 follow-up) ----
    st, dev_json = raw_github(
        "https://raw.githubusercontent.com/taishi-i/awesome-ChatGPT-repositories/develop/awesome-ChatGPT-repositories.json",
        "live-taishii-develop.json")
    txt = dev_json.decode("utf-8", "replace")
    out["_taishii_develop"] = {"http": st, "bytes": len(dev_json),
                               "free_ai_tokens_hits": txt.count("free-ai-tokens"),
                               "tokenmost_hits": txt.count("tokenmost.com")}
    print(f"TAISHII develop json: http={st} free-ai-tokens={txt.count('free-ai-tokens')} "
          f"tokenmost={txt.count('tokenmost.com')}", file=sys.stderr)
    st, dev_readme = raw_github(
        "https://raw.githubusercontent.com/taishi-i/awesome-ChatGPT-repositories/develop/README.md",
        "live-taishii-develop-readme.md")
    txt2 = dev_readme.decode("utf-8", "replace")
    out["_taishii_develop"]["readme_http"] = st
    out["_taishii_develop"]["readme_tokenmost_hits"] = txt2.count("tokenmost.com")
    out["_taishii_develop"]["readme_free_ai_tokens_hits"] = txt2.count("free-ai-tokens")

    # ---- site liveness ----
    for name, url in [("site_root", "https://tokenmost.com/"),
                      ("site_en", "https://tokenmost.com/en.html")]:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                out.setdefault("_site", {})[name] = r.status
        except Exception as e:
            out.setdefault("_site", {})[name] = f"ERR {str(e)[:80]}"
        time.sleep(0.2)

    st, rl = gh("/rate_limit", "rate.json")
    calls += 1
    if st == 200:
        out["_rate"] = rl.get("resources", {}).get("core")

    (HERE / "patrol_summary.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nAPI calls: ~{calls}", file=sys.stderr)


if __name__ == "__main__":
    main()
