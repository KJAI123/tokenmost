#!/usr/bin/env python3
"""r1 eudk/awesome-ai-tools — Model comparison & pricing 节末（Price Per Token 行后）追加一行。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ghlib, submit

UP = 'eudk/awesome-ai-tools'
BRANCH = 'add-tokenmost'
LINE = ('- [TokenMost](https://tokenmost.com/en.html) - Directory of AI credit and discount offers '
        'from official providers, marking each entry with the date it was last checked.')
ANCHOR = ('- [Price Per Token](https://pricepertoken.com) - Compares LLM API pricing across providers, '
          'with token counters, cost calculators and benchmark data.')


def edit(work):
    p = os.path.join(work, 'README.md')
    before = open(p, encoding='utf-8').read()
    assert 'tokenmost' not in before.lower(), 'README already mentions tokenmost'
    assert before.count(ANCHOR) == 1, before.count(ANCHOR)
    after = before.replace(ANCHOR, ANCHOR + '\n' + LINE, 1)
    assert after.count('\n') - before.count('\n') == 1
    assert 'tokenmost.com/en.html' in after
    open(p, 'w', encoding='utf-8').write(after)
    return [('README.md', before, after)]


body = '''<!-- Please read CONTRIBUTING.md first. One product per pull request. Incomplete templates are closed. -->

## What this pull request does

- [x] Adds a new entry
- [ ] Fixes or updates an existing entry (link, name, description, section)
- [ ] Moves a discontinued product to the AI Graveyard
- [ ] Other (docs, formatting)

## Entry

**Name:** TokenMost
**Official URL (HTTPS, no tracking parameters):** https://tokenmost.com/en.html
**Section › subsection:** Foundation Models & APIs › Model comparison & pricing

**The line I added** (format: `- [Name](https://example.com) - One neutral sentence ending with a period.`):

```markdown
- [TokenMost](https://tokenmost.com/en.html) - Directory of AI credit and discount offers from official providers, marking each entry with the date it was last checked.
```

## About the tool

**What it does, in one or two plain sentences:**
TokenMost is a reference site that tracks credit, trial-credit and discount offers across LLM providers — a deals-focused complement to the comparison entries already in this subsection (Price Per Token, HandyAI, AI Models Catalog). Each offer links to the provider's official page, carries the date it was last checked, and is marked verified, pending re-check, or expired. The underlying dataset is also published as open data (deals.json, llms.txt, RSS).

**Type:** website

**My relationship to it:** creator (I maintain the site)

**Independent evidence that it is real and in use** (at least one link that is not your own site or social account — e.g. repository activity, press, reviews, community discussion):

- Listed in [cssmagic/Awesome-AI](https://github.com/cssmagic/Awesome-AI) under "More Models and Resources" (PR #80, merged Dec 2026): [README.md](https://github.com/cssmagic/Awesome-AI/blob/master/README.md)
- Listed in [dalisoft/awesome-ai-coding](https://github.com/dalisoft/awesome-ai-coding) "Other LLM related resources" (PR #171, merged Nov 2026)
- The dataset mirror [KJAI123/free-ai-tokens](https://github.com/KJAI123/free-ai-tokens) receives automated daily commits (last push 2026-12-24)

## Checklist

- [x] I searched the repository for the product name **and** its domain; it is not already listed or submitted.
- [x] It is publicly available and usable today (no waitlist, no "coming soon").
- [x] The link is the official home page, uses HTTPS and has no referral, affiliate or tracking parameters.
- [x] The description is one neutral sentence: no superlatives, prices, user counts, emojis or "free / no sign-up" claims.
- [x] The entry is in alphabetical order within its subsection.
- [x] This pull request changes only the line(s) described above.
'''

if __name__ == '__main__':
    rec = submit.run_pr(UP, BRANCH, 'Add TokenMost to Model comparison & pricing',
                        'Add TokenMost to Model comparison & pricing', body, edit,
                        '/Users/a1234/.zcode/workspace/9bdf93fc-af54-47d9-9aab-633bc1f72cf5/tokenmost/work/backlinks-1000/tokenmost/2026-12-24/receipt-pr-r1.json')
    print(ghlib.scrub(rec)[:600])
