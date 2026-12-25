#!/usr/bin/env python3
"""Shared fork->branch->commit->push->PR flow (2026-12-20 batch). Token from git credential fill."""
import datetime, json, os, shutil, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ghlib

AUTHOR = ('KJAI123', 'KJAI123@users.noreply.github.com')
WORKROOT = '/tmp/batch-20261224/work'

def now():
    return datetime.datetime.now().astimezone().replace(microsecond=0).isoformat()

def save(path, obj):
    obj = json.loads(ghlib.scrub(obj))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(json.dumps(obj, ensure_ascii=False, indent=1) + '\n')
    return path

def find_freefork_slot(upstream):
    """GitHub auto-renames colliding forks like repo-1; return the actual fork name or None."""
    st, search = ghlib.gh('GET', '/search/repositories?q=repo:%s' % upstream)
    return None

def ensure_fork(upstream, me, default_branch):
    fork_full = None
    # existing fork under my account with any suffix?
    repo_name = upstream.split('/')[1]
    for cand in (repo_name, repo_name + '-1', repo_name + '-2'):
        st, f = ghlib.gh('GET', '/repos/%s/%s' % (me, cand))
        if st == 200 and f.get('fork') and f.get('parent', {}).get('full_name') == upstream:
            fork_full = f['full_name']
            break
    created = False
    if not fork_full:
        st, f = ghlib.gh('POST', '/repos/%s/forks' % upstream, {'default_branch_only': True})
        assert st in (200, 202), (st, ghlib.scrub(f)[:300])
        fork_full = f['full_name']
        created = True
        for _ in range(30):
            if subprocess.run(['git', 'ls-remote', '--exit-code',
                               'https://github.com/%s.git' % fork_full, 'HEAD'],
                              capture_output=True).returncode == 0:
                break
            time.sleep(3)
    # sync fork default branch to upstream
    st, r = ghlib.gh('POST', '/repos/%s/merge-upstream' % fork_full, {'branch': default_branch})
    synced = st in (200, 201)
    return fork_full, created, synced, st

def run_pr(upstream, branch, commit_msg, title, body, edit_fn, receipt_path, base=None):
    me = ghlib.ME or ghlib.whoami()['login']
    rec = {'target': 'https://github.com/' + upstream, 'account': me,
           'started_at': now(), 'status': 'started'}
    # dedupe: nothing of mine in this repo (retry; search API occasionally 422s transiently)
    total, qform = None, None
    for q in ['repo:%s+involves:%s' % (upstream, me), 'repo:%s+author:%s' % (upstream, me)]:
        for _ in range(3):
            st, s = ghlib.gh('GET', '/search/issues?q=' + q)
            if st == 200:
                total, qform = s.get('total_count'), q
                break
            time.sleep(4)
        if total is not None:
            break
    assert total is not None, 'search API 连续失败'
    rec['prior_involvements'] = total
    rec['dedupe_query'] = qform
    assert total == 0, '已有本账号关联 PR/Issue，跳过'
    # upstream head
    st, repo = ghlib.gh('GET', '/repos/' + upstream)
    assert st == 200 and not repo.get('archived')
    base = base or repo['default_branch']
    st, head = ghlib.gh('GET', '/repos/%s/commits/%s' % (upstream, base))
    assert st == 200
    rec['upstream_head_sha'] = head['sha']
    rec['upstream_stars_at_submit'] = repo['stargazers_count']
    fork_full, created, synced, sync_st = ensure_fork(upstream, me, base)
    rec.update(fork=fork_full, fork_created=created, fork_synced=synced, fork_sync_status=sync_st)
    if not synced and not created:
        rec['fork_sync_note'] = 'merge-upstream 未快进（可能已同步或分叉），继续用远程头'
    work = os.path.join(WORKROOT, upstream.split('/')[1])
    os.makedirs(WORKROOT, exist_ok=True)
    if not os.path.isdir(os.path.join(work, '.git')):
        if os.path.isdir(work):
            shutil.rmtree(work)
        ghlib.git(WORKROOT, 'clone', '--quiet', '--depth', '1',
                  'https://github.com/%s.git' % fork_full, work)
    ghlib.git(work, 'checkout', '--quiet', '-B', branch)
    fork_head = ghlib.git(work, 'rev-parse', 'HEAD').strip()
    st, head2 = ghlib.gh('GET', '/repos/%s/commits/%s' % (upstream, base))
    assert st == 200 and head2['sha'] == head['sha'], 'upstream HEAD 在流程中变动'
    if fork_head != head['sha']:
        raise RuntimeError('fork HEAD %s != upstream HEAD %s' % (fork_head[:8], head['sha'][:8]))
    changes = edit_fn(work)  # returns list of (relpath, before, after)
    for rel, before, after in changes:
        assert before != after, rel
    rec['files'] = [{'path': rel, 'additions': after.count('\n') - before.count('\n'),
                     'bytes_before': len(before.encode()), 'bytes_after': len(after.encode())}
                    for rel, before, after in changes]
    for rel, _b, after in changes:
        ghlib.git(work, 'add', '--', rel)
    ghlib.git(work, 'commit', '--quiet', '-m', commit_msg)
    rec['commit_sha'] = ghlib.git(work, 'rev-parse', 'HEAD').strip()
    rec['commit_subject'] = commit_msg
    ghlib.git(work, 'push', '--quiet', '-u', 'origin', branch)
    time.sleep(3)
    st, pr = ghlib.gh('POST', '/repos/%s/pulls' % upstream,
                      {'title': title, 'head': '%s:%s' % (me, branch), 'base': base,
                       'body': body, 'maintainer_can_modify': True})
    assert st == 201, (st, ghlib.scrub(pr)[:400])
    rec.update(status='submitted-pr-open', pr_url=pr['html_url'], pr_number=pr['number'],
               pr_state=pr['state'], pr_title=pr['title'], submitted_at=now())
    save(receipt_path, rec)
    print('PR opened:', pr['html_url'])
    return rec
