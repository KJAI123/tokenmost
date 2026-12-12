# -*- coding: utf-8 -*-
"""dashboard_refresh.py — 运营中台看板刷新入口
用法:
  python3 tools/dashboard_refresh.py                    # 用 dashboard-data.json 刷新 dashboard.html
  python3 tools/dashboard_refresh.py <data.json> <out>  # 指定数据与输出（隔离测试用）
依赖: 仅标准库。数据 / 模板 / 样式 / 渲染分离:
  dashboard-data.json  数据——日常只改它
  dashboard.tpl.html   页面结构模板（含 __CSS__、__DATA__ 两个占位符）
  dashboard.css        全部样式——生成时内联进 <style>，产物仍是可离线打开的单文件
  dashboard.html       产物——每次运行整文件重写，不要直接改它（会被覆盖）
调样式/改版式请改 dashboard.css 与 dashboard.tpl.html；本地实时预览用 tools/dashboard_serve.py。
"""
import json, re, sys, os
from datetime import datetime
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TPL_PATH = os.path.join(ROOT, "dashboard.tpl.html")
CSS_PATH = os.path.join(ROOT, "dashboard.css")


def load_data(path):
    return json.load(open(path, encoding="utf-8"))


def render(data, tpl_path=TPL_PATH, css_path=CSS_PATH):
    """单文件 HTML = 模板 + 内联样式 + 内联数据。占位符用函数替换，内容里的反斜杠原样保留。"""
    tpl = open(tpl_path, encoding="utf-8").read()
    css = open(css_path, encoding="utf-8").read()
    html = re.sub(r"__CSS__", lambda m: css, tpl)
    return re.sub(r"__DATA__", lambda m: json.dumps(data, ensure_ascii=False), html)


if __name__ == "__main__":
    data_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "dashboard-data.json")
    out_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, "dashboard.html")

    data = load_data(data_path)
    if ".." in str(out_path).replace("\\", "/").split("/"):  # 写路径收口：拒绝 .. 穿越（合法传仓内路径或绝对路径，行为不变）
        raise ValueError("输出路径包含 .. 已拦截: %s" % out_path)
    open(out_path, "w", encoding="utf-8").write(render(data))
    print(f"refreshed: {out_path} ({os.path.getsize(out_path)} bytes) from {data_path} (updated={data.get('updated')})")
