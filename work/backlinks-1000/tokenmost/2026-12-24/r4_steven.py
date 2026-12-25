#!/usr/bin/env python3
"""r4 steven2358/awesome-generative-ai — Issue 建议（PR 通道 11-20 起限协作者，README 指明 issue 路线）。"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ghlib

UP = 'steven2358/awesome-generative-ai'
TITLE = 'Suggestion: TokenMost — a tracker of AI credit and discount offers (More lists)'

BODY = '''Hi — per the Nov 20 note, automated pull requests are restricted to collaborators, and the README points submitters to the issue route for suggestions, so here I am.

**What I'd like to suggest:** TokenMost (https://tokenmost.com/en.html) — a directory that tracks free AI credit, trial-credit and discount offers across LLM providers. Every offer links to the provider's official page and carries the date it was last checked; entries are marked verified, pending re-check, or expired, and expired offers are demoted rather than left on the list. The dataset is open: deals.json / llms.txt / RSS via [free-ai-tokens](https://github.com/KJAI123/free-ai-tokens) (auto-synced daily).

**Why it might earn a spot under "More lists":** a large share of the projects catalogued in this repo (LLM APIs, coding assistants, image/audio services) have free tiers or trial credits, and figuring out which of those are actually still live is its own small problem — this is a tracker for exactly that slice, in the spirit of the other ecosystem lists already collected there.

A ready-to-paste line, in the section's format:

```markdown
- [TokenMost](https://tokenmost.com/en.html) - Tracks which AI provider credit and discount offers are currently live, with official links and last-checked dates.
```

If it doesn't meet the main-list bar, the Discoveries list would be a perfectly good home — whatever you think fits best. And if it simply doesn't fit, closing is fine, no hard feelings.

Disclosure: I maintain TokenMost (the site and the dataset repo linked above). Links checked 2026-12-24.
'''


def main():
    me = ghlib.whoami()['login']
    assert me == 'KJAI123', me
    st, s = ghlib.gh('GET', '/search/issues?q=repo:%s+involves:%s' % (UP, me))
    assert st == 200 and s.get('total_count') == 0, (st, s.get('total_count'))
    rec = {'target': 'https://github.com/' + UP, 'account': me,
           'started_at': ghlib_now(), 'dedupe': s.get('total_count'), 'kind': 'issue'}
    st, repo = ghlib.gh('GET', '/repos/' + UP)
    assert st == 200 and not repo.get('archived')
    rec['upstream_stars_at_submit'] = repo['stargazers_count']
    st, iss = ghlib.gh('POST', '/repos/%s/issues' % UP, {'title': TITLE, 'body': BODY})
    assert st == 201, (st, ghlib.scrub(iss)[:400])
    rec.update(status='submitted-issue-open', issue_url=iss['html_url'], issue_number=iss['number'],
               submitted_at=ghlib_now())
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'receipt-issue-r4.json')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(ghlib.scrub(rec))
    print('Issue opened:', iss['html_url'])


def ghlib_now():
    import datetime
    return datetime.datetime.now().astimezone().replace(microsecond=0).isoformat()


if __name__ == '__main__':
    main()
