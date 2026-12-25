#!/usr/bin/env python3
"""Shared GitHub helper: token via `git credential fill` (never echoed/logged)."""
import base64, json, subprocess, urllib.error, urllib.request

def _token():
    r = subprocess.run(['git', 'credential', 'fill'], input='protocol=https\nhost=github.com\n\n',
                       capture_output=True, text=True)
    tok = None
    for line in r.stdout.splitlines():
        if line.startswith('password='):
            tok = line[len('password='):]
    if not tok:
        raise RuntimeError('git credential fill: no password')
    return tok

TOKEN = _token()
ME = None

def gh(method, path, payload=None):
    data = json.dumps(payload, ensure_ascii=False).encode('utf-8') if payload is not None else None
    req = urllib.request.Request('https://api.github.com' + path, data=data, method=method,
                                 headers={'Authorization': 'Bearer ' + TOKEN,
                                          'Accept': 'application/vnd.github+json',
                                          'Content-Type': 'application/json',
                                          'User-Agent': 'tokenmost-ops'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            raw = r.read().decode('utf-8')
            return r.status, (json.loads(raw) if raw.strip() else {})
    except urllib.error.HTTPError as e:
        raw = e.read().decode('utf-8', 'replace')
        try:
            return e.code, json.loads(raw)
        except Exception:
            return e.code, {'_raw': raw[:300]}

def scrub(obj):
    s = json.dumps(obj, ensure_ascii=False)
    return s.replace(TOKEN, '***')

def whoami():
    global ME
    st, u = gh('GET', '/user')
    assert st == 200, (st, scrub(u)[:200])
    ME = u['login']
    return {'login': ME, 'id': u['id'], 'type': u['type']}

def git(repo_dir, *args):
    auth = 'AUTHORIZATION: basic ' + base64.b64encode(('x-access-token:' + TOKEN).encode()).decode()
    env = dict(os.environ_, GIT_TERMINAL_PROMPT='0') if False else None
    import os
    env = dict(os.environ, GIT_TERMINAL_PROMPT='0')
    cmd = ['git', '-c', 'credential.helper=', '-c', 'http.extraheader=' + auth] + list(args)
    r = subprocess.run(cmd, cwd=repo_dir, capture_output=True, text=True, env=env)
    if r.returncode != 0:
        err = (r.stderr or r.stdout)[-300:].replace(TOKEN, '***')
        raise RuntimeError('git %s failed: %s' % (args[0], err))
    return r.stdout

def rate():
    st, r = gh('GET', '/rate_limit')
    c = r['resources']['core']
    return 'core: %d/%d reset %s' % (c['remaining'], c['limit'], c['reset'])
