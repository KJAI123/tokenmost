# -*- coding: utf-8 -*-
"""dashboard_serve.py — 运营中台看板本地预览（调样式/改版式时用）
用法:
  python3 tools/dashboard_serve.py [--port 8793]
打开 http://127.0.0.1:<port>/ —— 每次请求都用 dashboard-data.json + dashboard.tpl.html + dashboard.css
实时渲染，改完源文件刷新页面即可看到效果。仅监听 127.0.0.1，不写任何文件；
正式产物仍由 tools/dashboard_refresh.py 生成到 dashboard.html。
"""
import argparse
import os
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dashboard_refresh as dr  # noqa: E402

DATA_PATH = os.path.join(dr.ROOT, "dashboard-data.json")
PAGES = ("/", "/index.html", "/dashboard.html")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.split("?", 1)[0] in PAGES:
            body = dr.render(dr.load_data(DATA_PATH)).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(404)
            self.send_header("Content-Length", "0")
            self.end_headers()

    def log_message(self, *args):  # 预览服务保持安静
        pass


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="运营中台看板本地实时预览")
    ap.add_argument("--port", type=int, default=8793)
    args = ap.parse_args()
    httpd = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    print(f"preview: http://127.0.0.1:{args.port}/  (Ctrl+C 停止)", flush=True)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
