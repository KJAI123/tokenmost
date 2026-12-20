#!/usr/bin/env python3
"""额度重置监控管线（reset_watch.py）：从 whenreset.app 免费 JSON API 拉取
Codex / Claude 的官方宣布重置事件，与 data-research/quota-resets.json 的
已记录 last_reset 比对；发现更新的重置则更新数据文件（标 pending_review
待人工确认中文口径），Gemini 反重力 / Grok Bot 暂无机器可读源，记录人工检查提醒。

设计：任何失败（网络/解析）都不抛出——写 watch 报告并保持现有数据不变，
绝不因监控失效破坏看板构建。被 check.py 在 build_reset_board 之前调用。
零 argv 文件 I/O；仅 https + 私网 IP 拒绝（SSRF 加固）。"""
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
        products = api.get("products", {})
    except Exception as e:  # 监控失效不破坏构建
        report["error"] = "%s: %s" % (type(e).__name__, str(e)[:120])
        WATCH_OUT.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
        print("reset_watch: 拉取失败（%s），数据保持不变" % report["error"])
        return 0
    api_generated = api.get("generated_at", "")

    for p in data["platforms"]:
        pid = PRODUCT_MAP.get(p["id"])
        if not pid:
            report["manual_watch"].append(
                {"id": p["id"], "why": "无机器可读跟踪源", "sources": [s for e in p["last_reset"].get("sources", []) for s in [e]]})
            continue
        ev = (products.get(pid) or {}).get("latest_event") or {}
        ts = ev.get("ts") or ""
        if not ts:
            report["manual_watch"].append({"id": p["id"], "why": "API 无 latest_event"})
            continue
        bj_date = datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(BJ).date().isoformat()
        recorded = p.get("last_reset", {}).get("date", "")
        if bj_date <= recorded:
            continue
        old = dict(p["last_reset"])
        kind_label = ev.get("kind_label") or {"reset": "额度重置", "bank": "储备重置"}.get(ev.get("type"), "额度重置")
        scope_label = ev.get("scope_label") or ""
        p["last_reset"] = {
            "date": bj_date,
            "type": kind_label,
            "scope": "官方宣布（whenreset 社区雷达逐轮记录，待人工确认）",
            "note": "%s；来源 @%s：%s" % (scope_label, ev.get("source", ""), (ev.get("summary") or "")[:80]),
            "sources": list(dict.fromkeys([ev.get("url", ""), TRACKER] + p["last_reset"].get("sources", []))),
            "pending_review": True,
        }
        nxt = (products.get(pid) or {}).get("next_estimate")
        if nxt:
            p["next_hint"]["text"] = "社区预计 %s（非官方承诺）" % nxt
        report["changes"].append({"id": p["id"], "from": old, "to": p["last_reset"]})

    WATCH_OUT.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("reset_watch: API 数据截至 %s，变更 %d 条，人工盯防 %d 家" % (
        api_generated, len(report["changes"]), len(report["manual_watch"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
