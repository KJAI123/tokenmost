#!/usr/bin/env python3
"""Capture unverified monitoring leads. Never overwrite reviewed quota history."""
import ipaddress
import json
import re
import socket
import sys
import urllib.request
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data-research" / "quota-resets.json"
WATCH_OUT = ROOT / "data-research" / "quota-reset-watch.json"
API = "https://whenreset.app/api/v1/latest.json"
TRACKER = "https://whenreset.app/api/"
BJ = timezone(timedelta(hours=8))
UA = {"User-Agent": "Mozilla/5.0 (compatible; tokenmost-ops-verify)"}
PRODUCT_MAP = {"codex": "codex", "claude": "claude"}  # gemini/grok 暂无机器可读源，人工维护


def fetch_json(url: str):
    p = urlparse(url)
    if p.scheme != "https" or not p.hostname:
        raise ValueError("仅允许 https 绝对地址")
    for info in socket.getaddrinfo(p.hostname, 443):
        a = ipaddress.ip_address(info[4][0])
        if a.is_private or a.is_loopback or a.is_link_local or a.is_reserved or a.is_multicast:
            raise ValueError("已拦截内网地址: %s" % a)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8", "ignore"))


def main() -> int:
    now = datetime.now(BJ)
    data = json.loads(DATA.read_text(encoding="utf-8"))
    report = {"checked_at": now.isoformat(timespec="seconds"), "source": API,
              "changes": [], "manual_watch": [], "error": None}
    try:
        api = fetch_json(API)
        products = api['products']
        if not isinstance(products, dict):
            raise ValueError("bad product map")
        for p in data['platforms']:
            pid = PRODUCT_MAP.get(p['id'])
            if not pid:
                report['manual_watch'].append({'id':p['id'], 'why':'手查官方说明', 'sources':[p['policy']]})
                continue
            try:
                item = products.get(pid) or {}
                ev = item.get('latest_event') or {}
                at = datetime.fromisoformat(ev['ts'].replace('Z','+00:00'))
                if at.tzinfo is None or at > now:
                    raise ValueError('时间未到或缺时区')
                key = at.astimezone(BJ).date().isoformat()
                prev = p.get('last_reset') or {}
                if key < prev.get('date',''):
                    continue
                url = ev.get('url') or ''
                info = urlparse(url)
                if info.scheme != 'https' or not info.hostname or info.username or any(c.isspace() for c in url):
                    raise ValueError('无有效来源')
                if key == prev.get('date') and url in prev.get('sources',[]):
                    continue
                report['changes'].append({'id':pid, 'from':prev,'to':{
                    'date':key,'ts':at.astimezone(BJ).isoformat(),'type':str(ev.get('type',''))[:48],
                    'sources':[url,TRACKER], 'pending_review':True}})
            except (KeyError, TypeError, AttributeError, ValueError, OverflowError) as err:
                report['manual_watch'].append({'id':pid,'why':'待核时间或出处 / '+type(err).__name__, 'sources':[p['policy']]})
    except Exception as err:
        report["error"] = type(err).__name__ + ": " + str(err)[:120]
    WATCH_OUT.write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n",encoding='utf-8')
    print("reset_watch: 社区候选 %d，人工核对 %d，监控错误 %d" % (
        len(report['changes']),len(report['manual_watch']),int(bool(report['error']))))
    return 0

if __name__ == "__main__":
    sys.exit(main())
