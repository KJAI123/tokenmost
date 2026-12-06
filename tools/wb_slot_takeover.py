#!/usr/bin/env python3
"""Kimi WebBridge 槽位夺回：把桥接守护进程的连接从 Codex 内置浏览器那份扩展换回老板 Chrome 那份。

桥（127.0.0.1:10086）同一时刻只认一个扩展。两份扩展都在时谁先连上谁占位，另一份每 30 秒重连一次、次次被拒，
表现为桥只看得见 Codex 里那一页、对 Chrome 全盲。判别：`curl -s 127.0.0.1:10086/status | grep extension_id`
—— hinhmbbm… 是 Chrome（对），fldmhcel… 是 Codex 内置浏览器（错）。

  python3 tools/wb_slot_takeover.py            # 槽位在 Chrome 那份上就什么都不做
  python3 tools/wb_slot_takeover.py --dry-run  # 只报告当前持有者
  python3 tools/wb_slot_takeover.py --force    # 自检：槽位正常时也重跑一遍

做法：停掉守护进程，用一个门控占住端口（两份扩展都连不上），等 Codex 那份按固定时钟撞完一次门，
再放掉端口并自己把守护进程拉起来——两份扩展的重连时钟相差约 7 秒，Chrome 那份的下一次重连会先到。
桥会中断一两分钟，别在管线跑发布的时点用。
2026-12-06 用本脚本 --force 自检通过（23:23，从停进程到 Chrome 那份接上约 40 秒）。"""
import argparse
import json
import os
import select
import socket
import subprocess
import sys
import time
import urllib.request

WB = os.path.expanduser('~/.kimi-webbridge/bin/kimi-webbridge')
ADDR, PORT = '127.0.0.1', 10086
CHROME_EXT, CODEX_EXT = 'hinhmbbm', 'fldmhcel'
QUICK_WINDOW = 25      # 断线后头两次快速重连落在停进程后的 4 秒内，等过了这个窗口再认“时钟重连”
AFTER_CODEX = 0.7      # Codex 那份撞门后多久放端口
MAX_GATE = 150         # 门控最长占多久


def status():
    try:
        return json.load(urllib.request.urlopen(f'http://{ADDR}:{PORT}/status', timeout=2))
    except Exception:
        return None


def clock(t=None):
    t = time.time() if t is None else t
    return time.strftime('%H:%M:%S', time.localtime(t)) + ('%.2f' % (t % 1))[1:]


def ensure_daemon(log):
    # 放掉端口后立刻拉起，不能先等——Chrome 那份扩展 7 秒后就会来连，晚了这一轮就轮到 Codex 那份
    out = subprocess.run([WB, 'start'], capture_output=True, text=True)
    log(f'  start: {(out.stdout or out.stderr).strip()}')
    for _ in range(40):
        if status():
            return True
        time.sleep(0.3)
    return False


def main():
    ap = argparse.ArgumentParser(description='Kimi WebBridge 槽位夺回（换回 Chrome 那份扩展）')
    ap.add_argument('--dry-run', action='store_true', help='只报告当前持有者')
    ap.add_argument('--force', action='store_true', help='槽位已在 Chrome 那份上也重跑一遍（自检脚本用）')
    a = ap.parse_args()
    log = lambda m: print(m, flush=True)
    st = status()
    holder = (st or {}).get('extension_id') or ''
    if a.dry_run:
        log(f'daemon={"running" if st else "down"} extension_id={holder or "-"} connected={(st or {}).get("extension_connected")}')
        return 0
    if st and holder.startswith(CHROME_EXT) and st.get('extension_connected') and not a.force:
        log(f'{clock()} 槽位已在 Chrome 那份扩展上（{holder[:8]}…），不用动')
        return 0
    subprocess.run([WB, 'stop'], capture_output=True)
    gate = socket.socket()
    gate.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    for _ in range(60):
        try:
            gate.bind((ADDR, PORT))
            break
        except OSError:
            time.sleep(0.1)
    else:
        log('门控没抢到端口（守护进程可能已被 Kimi 重拉），未做任何事')
        return 2
    gate.listen(8)
    gate.setblocking(False)
    t_gate = time.time()
    release_at, ok = None, False
    log(f'{clock()} 门控已占住端口，等 Codex 那份扩展按时钟重连…')
    try:
        while release_at is None and time.time() - t_gate < MAX_GATE:
            r, _, _ = select.select([gate], [], [], 0.3)
            now = time.time()
            if not r:
                continue
            conn, _ = gate.accept()
            conn.setblocking(False)
            buf, deadline = b'', now + 0.8
            while time.time() < deadline and b'\r\n\r\n' not in buf:
                r2, _, _ = select.select([conn], [], [], 0.1)
                if r2:
                    try:
                        chunk = conn.recv(4096)
                    except BlockingIOError:
                        continue
                    if not chunk:
                        break
                    buf += chunk
            conn.close()
            head = buf.decode('utf-8', 'replace')
            who = 'chrome' if CHROME_EXT in head else 'codex' if CODEX_EXT in head else ''
            if not who:
                continue
            waited = now - t_gate
            log(f'  {clock(now)} {who} 撞门（门控已等 {waited:.0f} 秒）')
            if who == 'codex' and waited >= QUICK_WINDOW:
                release_at = time.time() + AFTER_CODEX
    finally:
        if release_at is None:
            release_at = time.time()
        while time.time() < release_at:
            time.sleep(0.05)
        gate.close()
        ok = ensure_daemon(log)
    if not ok:
        log(f'{clock()} 守护进程没起来，需要人工看 kimi-webbridge status')
        return 3
    log(f'{clock()} 守护进程已由本脚本拉起，等 Chrome 那份扩展的下一次重连…')
    deadline = time.time() + 45
    while time.time() < deadline:
        st = status() or {}
        if st.get('extension_connected'):
            break
        time.sleep(1)
    holder = st.get('extension_id') or ''
    good = holder.startswith(CHROME_EXT)
    log(f'{clock()} 结果：extension_id={holder or "-"} version={st.get("extension_version")} -> {"已回到 Chrome" if good else "仍是另一份，隔一分钟再跑一次"}')
    return 0 if good else 1


if __name__ == '__main__':
    sys.exit(main())
