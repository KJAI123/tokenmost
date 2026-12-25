#!/usr/bin/env python3
"""r2 dukeluo/awesome-awesome-ai — AI Directories 表末（星数降序最后位）加一行。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ghlib, submit

UP = 'dukeluo/awesome-awesome-ai'
BRANCH = 'add-tokenmost-dir'
ANCHOR = ('| [Awesome AIGC Tutorials](https://github.com/luban-agi/Awesome-AIGC-Tutorials) | Curated tutorials '
          'and resources for Large Language Models, AI Painting, and more. | ![stars](https://img.shields.io/github/stars/luban-agi/Awesome-AIGC-Tutorials?style=flat) '
          '| ![last commit](https://img.shields.io/github/last-commit/luban-agi/Awesome-AIGC-Tutorials?style=flat) |')
ROW = ('| [TokenMost](https://github.com/KJAI123/tokenmost) | Source code of TokenMost (tokenmost.com), a directory '
       'tracking AI credit and discount offers across providers, each entry marked with its latest check date. '
       '| ![stars](https://img.shields.io/github/stars/KJAI123/tokenmost?style=flat) '
       '| ![last commit](https://img.shields.io/github/last-commit/KJAI123/tokenmost?style=flat) |')


def edit(work):
    p = os.path.join(work, 'README.md')
    before = open(p, encoding='utf-8').read()
    assert 'tokenmost' not in before.lower(), 'README already mentions tokenmost'
    assert before.count(ANCHOR) == 1, before.count(ANCHOR)
    after = before.replace(ANCHOR, ANCHOR + '\n' + ROW, 1)
    assert after.count('\n') - before.count('\n') == 1
    assert 'KJAI123/tokenmost' in after
    open(p, 'w', encoding='utf-8').write(after)
    return [('README.md', before, after)]


body = '''## What does this PR add or change?

- Repository: https://github.com/KJAI123/tokenmost
- Category: AI Directories

What it is: the source repository of TokenMost (https://tokenmost.com/en.html), a curated directory that tracks free AI credit, trial-credit and discount offers across LLM providers (Zhipu/Z.ai, DeepSeek, Kimi, MiniMax, OpenAI, Gemini, Groq and others; 270+ published entries as of 2026-12-24). Every offer links to the provider's official page and carries the date it was last checked; entries are marked verified, pending re-check, or expired.

Why I believe it fits "AI Directories" under the early-stage clause (criterion 4):

- Curated data collection, not a product wall: every entry links directly to the provider's official page; no referral links, no paid placement, no ads on the site
- Structured taxonomy: per-provider pages, claim guides, quota comparison; the whole dataset is published as open data (deals.json / llms.txt / RSS)
- Actively maintained: automated daily sync plus human review (last push 2026-12-24); not archived
- I am aware 5 stars is far below the 500-star norm — flagging that up front rather than hiding it. If you judge it doesn't meet the bar yet, closing is completely fine.

## Inclusion Checklist

- [x] The repository is a genuine awesome list or curated AI resource (not a standalone app/SaaS or single-product promo). — it is the open source of a multi-provider deals directory, not one product's promo
- [x] Items inside the list link directly to primary sources / GitHub repos (not an SEO/backlink aggregator or open startup ad wall). — every offer links to the provider's official page
- [x] The repository is active (not archived, with commits within the last 12 months, or is a qualifying evergreen classic). — daily commits, last push 2026-12-24
- [x] The link uses the canonical `https://github.com/KJAI123/tokenmost` format with matching `stars` and `last-commit` shields.io badges.
- [x] The row is inserted in descending star-count order within its category. — 5 stars, therefore last, after Awesome AIGC Tutorials (4,579)
- [x] The description is concise, objective, and free of marketing hype.

Disclosure: I maintain TokenMost. Links checked 2026-12-24 (HTTP 200).
'''

if __name__ == '__main__':
    rec = submit.run_pr(UP, BRANCH, 'docs: add TokenMost to AI Directories',
                        'docs: add TokenMost to AI Directories', body, edit,
                        '/Users/a1234/.zcode/workspace/9bdf93fc-af54-47d9-9aab-633bc1f72cf5/tokenmost/work/backlinks-1000/tokenmost/2026-12-24/receipt-pr-r2.json')
    print(ghlib.scrub(rec)[:600])
