#!/usr/bin/env python3
"""流量「人味口径」拆分：官方 traffic_report 的会话数把所有带 Mozilla UA 的 IP 都算进去，
其中大量是只抓 HTML 的脚本/爬虫（UA 伪装成 Chrome）和平台链接预览渲染器。本工具按行为再拆一层：

  htmlIP    当天请求过 HTML 页的 IP 数
  mozIP     其中 UA 像浏览器的（≈ 官方「会话」口径）
  browser   其中 HTML 之后还加载了 ≥2 个静态资源的（真浏览器，或真渲染的预览器）
  clickIP   browser 里触发过点击事件（领取/分享/RSS，/assets/interaction.txt）的 IP —— 最强的人味信号
  extRefIP  browser 里带外部 referer 的 IP
  clicks    当天点击事件总数

真实访问的合理区间 ≈ [clickIP, browser]。在服务器上跑（只输出聚合数，不输出 IP）：
  python3 tools/traffic_human_split.py --days 7 [--log /www/wwwlogs/tokenmost.com.log] [--self-ip <本机出口IP>]
python3.6 兼容。
"""
import argparse
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone

BJ = timezone(timedelta(hours=8))
LINE = re.compile(r'^(\S+) \S+ \S+ \[([^]]+)\] "([A-Z]+) ([^ ]+) HTTP/[^"]+" (\d{3}) [\d-]+ "([^"]*)" "([^"]*)"')
BOT = re.compile(r'bot|spider|crawler|headless|lighthouse|selenium|playwright|puppeteer|preview|monitor|curl|wget|python'
                 r'|go-http|httpclient|httpx|scrapy|slurp|facebookexternal|petalbot|censys|zgrab|masscan|nmap', re.I)


def day_keys(days):
    today = datetime.now(BJ).date()
    return [(today - timedelta(days=n)).strftime('%d/%b/%Y') for n in range(days - 1, -1, -1)]


def summarize(log, keys, self_ip=''):
    rows = defaultdict(lambda: {'asset': 0, 'ev': 0, 'ref': 0, 'ua': 0, 'self': 0})
    with open(log, 'rt', errors='replace') as f:
        for line in f:
            m = LINE.match(line)
            if not m:
                continue
            addr, stamp, method, target, status, ref, ua = m.groups()
            day = stamp[:11]
            if day not in keys or method not in ('GET', 'HEAD') or status not in ('200', '304') or addr in ('127.0.0.1', '::1'):
                continue
            path = target.split('?')[0]
            d = rows[(day, addr)]
            if path.startswith('/assets/') and 'interaction.txt' not in path:
                d['asset'] += 1
                continue
            if 'interaction.txt' in path:
                d['ev'] += 1
                continue
            if not (path == '/' or path.endswith('.html') or path.endswith('/')):
                continue
            if 'Mozilla/' in ua and not BOT.search(ua):
                d['ua'] += 1
                if ref.startswith('http') and 'tokenmost.com' not in ref.split('/')[2]:
                    d['ref'] += 1
            if self_ip and addr == self_ip:
                d['self'] += 1
    out, total = [], Counter()
    for day in keys:
        day_rows = [v for (d, _), v in rows.items() if d == day]
        moz = [v for v in day_rows if v['ua']]
        browser = [v for v in moz if v['asset'] >= 2]
        clicks = sum(v['ev'] for v in day_rows)
        rec = {'day': day, 'htmlIP': len(day_rows), 'mozIP': len(moz), 'browser': len(browser),
               'clickIP': sum(1 for v in browser if v['ev']), 'extRefIP': sum(1 for v in browser if v['ref']),
               'selfIP': sum(1 for v in moz if v['self']), 'clicks': clicks}
        out.append(rec)
        for k in ('htmlIP', 'mozIP', 'browser', 'clickIP', 'clicks'):
            total[k] += rec[k]
    return out, total


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--days', type=int, default=7)
    ap.add_argument('--log', default='/www/wwwlogs/tokenmost.com.log')
    ap.add_argument('--self-ip', default='', help='本机/自动化出口 IP，单独计数（不计入真人）')
    ap.add_argument('--json', action='store_true', help='输出 JSON 而不是表格')
    a = ap.parse_args()
    keys = day_keys(a.days)
    out, total = summarize(a.log, keys, a.self_ip)
    if a.json:
        print(json.dumps({'days': out, 'total': dict(total), 'note': 'human-plausible range per day ≈ [clickIP, browser]'},
                         ensure_ascii=False, indent=1))
        return
    print('%-12s %6s %6s %8s %8s %8s %7s %7s' % ('day', 'htmlIP', 'mozIP', 'browser', 'clickIP', 'extRefIP', 'selfIP', 'clicks'))
    for r in out:
        print('%-12s %6d %6d %8d %8d %8d %7d %7d' % (r['day'], r['htmlIP'], r['mozIP'], r['browser'], r['clickIP'],
                                                     r['extRefIP'], r['selfIP'], r['clicks']))
    n = max(1, len(out))
    print('日均(%.0f 天): mozIP %d | browser %d | clickIP %d | clicks %d' % (
        n, total['mozIP'] / n, total['browser'] / n, total['clickIP'] / n, total['clicks'] / n))
    print('真实访问合理区间 ≈ [clickIP, browser]；mozIP ≈ traffic_report 的会话口径（含只抓 HTML 的脚本与链接预览渲染器）')


if __name__ == '__main__':
    main()
