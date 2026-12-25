#!/usr/bin/env python3
"""r3 dr-mushtaq/Awesome-AI-Tools-Resources — Important Github Repo 表加一行（Awesome AI Startups 行后）。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ghlib, submit

UP = 'dr-mushtaq/Awesome-AI-Tools-Resources'
BRANCH = 'add-tokenmost-repo'
ANCHOR = ('| [**Awesome AI Startups**](https://github.com/nowork-studio/awesome-ai-startups) | '
          'Curated open-source directory of indie-built AI startups, open to free pull request submissions')
ROW = ('| [**TokenMost**](https://github.com/KJAI123/tokenmost) | Source code of TokenMost '
       '(https://tokenmost.com/en.html), an AI credit and discount tracker with a last-checked date on every '
       'entry; open data as deals.json / llms.txt / RSS |')


def edit(work):
    p = os.path.join(work, 'README.md')
    before = open(p, encoding='utf-8').read()
    assert 'tokenmost' not in before.lower(), 'README already mentions tokenmost'
    idx = before.find(ANCHOR)
    assert idx >= 0 and before.count(ANCHOR) == 1, before.count(ANCHOR)
    eol = before.index('\n', idx)
    after = before[:eol + 1] + ROW + '\n' + before[eol + 1:]
    assert after.count('\n') - before.count('\n') == 1
    open(p, 'w', encoding='utf-8').write(after)
    return [('README.md', before, after)]


body = '''Adds one row to the **Important Github Repo** section, right after Awesome AI Startups (same pattern as merged PR #202 — a curated directory referenced as a repo entry).

What TokenMost is: a directory of AI credit, trial-credit and discount offers across LLM providers (Zhipu/Z.ai, DeepSeek, Kimi, MiniMax, OpenAI, Gemini, Groq and others; 270+ published entries as of 2026-12-24). Every entry links to the provider's official page and carries the date it was last checked, and the whole dataset is published as open data (deals.json / llms.txt / RSS).

Row added:

```markdown
| [**TokenMost**](https://github.com/KJAI123/tokenmost) | Source code of TokenMost (https://tokenmost.com/en.html), an AI credit and discount tracker with a last-checked date on every entry; open data as deals.json / llms.txt / RSS |
```

Kept to the section's existing Title/Link + Description table format.

Disclosure: I maintain TokenMost. Links checked 2026-12-24 (both HTTP 200).
'''

if __name__ == '__main__':
    rec = submit.run_pr(UP, BRANCH, 'Add TokenMost to Important Github Repo',
                        'Add TokenMost to Important Github Repo', body, edit,
                        '/Users/a1234/.zcode/workspace/9bdf93fc-af54-47d9-9aab-633bc1f72cf5/tokenmost/work/backlinks-1000/tokenmost/2026-12-24/receipt-pr-r3.json')
    print(ghlib.scrub(rec)[:600])
