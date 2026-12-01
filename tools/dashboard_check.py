# -*- coding: utf-8 -*-
"""dashboard_check.py — 运营中台看板契约检查（改版式/调样式后必跑）
用法: python3 tools/dashboard_check.py   （退出码 0=通过，1=有问题）
检查的是「数据绑定契约」而不是好不好看：
  1. 模板里 __CSS__ / __DATA__ 占位符各恰好一处，渲染后不残留
  2. JS 取数用到的元素 id 与 .sub 都还在（丢了看板就是空的）
  3. <script> 里每一条 D.a.b 取数路径在 dashboard-data.json 里真实存在
  4. 产物是自包含单文件：样式与结构不引用外部字体/CDN/图片/脚本
"""
import json, os, re, sys
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dashboard_refresh as dr  # noqa: E402

METHODS = {"map", "join", "includes", "toLocaleString", "filter", "length", "slice", "replace", "indexOf", "split", "forEach"}


def resolve(data, path):
    """逐段解析 D.a.b.c；末段若是值上的方法调用则放行。返回 (ok, 说明)"""
    cur = data
    for i, seg in enumerate(path.split(".")):
        if isinstance(cur, dict):
            if seg not in cur:
                return False, "D.%s 不存在" % ".".join(path.split(".")[: i + 1])
            cur = cur[seg]
        elif isinstance(cur, (list, str, int, float)) and seg in METHODS:
            return True, ""  # 值上的方法调用，如 D.kpis.ore.toLocaleString()
        else:
            return False, "D.%s 的父级不是对象（%s）" % (".".join(path.split(".")[: i + 1]), type(cur).__name__)
    return True, ""


class Scan(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.ids, self.has_sub, self.externals = [], False, []
        self._classes = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        self._classes += (a.get("class") or "").split()
        if tag == "link" or (tag == "script" and a.get("src")) or (tag in ("img", "iframe") and a.get("src")):
            self.externals.append("<%s %s>" % (tag, a.get("href") or a.get("src") or ""))


def main(tpl_path=dr.TPL_PATH, css_path=dr.CSS_PATH):
    data = dr.load_data(os.path.join(dr.ROOT, "dashboard-data.json"))
    tpl = open(tpl_path, encoding="utf-8").read()
    css = open(css_path, encoding="utf-8").read()
    html = dr.render(data, tpl_path, css_path)  # 显式传参：render 的默认值在定义时绑定
    problems = []

    for ph in ("__CSS__", "__DATA__"):
        if tpl.count(ph) != 1:
            problems.append("模板里 %s 出现 %d 次（应为 1）" % (ph, tpl.count(ph)))
    for ph in ("__CSS__", "__DATA__"):
        if ph in html:
            problems.append("渲染后仍残留 %s" % ph)

    scan = Scan()
    script = re.search(r"<script>(.*?)</script>", html, re.S)
    scan.feed(re.sub(r"<script>.*?</script>", "<script></script>", html, flags=re.S))
    ids = set(scan.ids)
    if len(scan.ids) != len(ids):
        problems.append("存在重复 id: %s" % sorted({i for i in ids if scan.ids.count(i) > 1}))
    for need in ("k-pub k-reads k-ammo k-bl k-ore k-geo coupon-note bl-merged bl-open bl-note "
                 "ammo-note acc art tl boss").split():
        if need not in ids:
            problems.append("缺少 id=%s" % need)
    if "sub" not in scan._classes:
        problems.append("缺少 class=\"sub\" 元素（.sub 被脚本用来写数据快照）")
    if scan.externals:
        problems.append("页面引用了外部资源: %s" % scan.externals)

    if not script:
        problems.append("没有 <script>")
    else:
        js = script.group(1)
        m = re.search(r"const D = (\{.*?\});\s*\n", js, re.S)
        if not m:
            problems.append("找不到 const D = {...};")
        else:
            try:
                embedded = json.loads(m.group(1))
                if embedded != data:
                    problems.append("内联数据与 dashboard-data.json 不一致")
            except Exception as e:
                problems.append("内联数据不是合法 JSON: %s" % e)
        paths = sorted(set(re.findall(r"\bD\.([A-Za-z_]\w*(?:\.[A-Za-z_]\w*)+)", js)))
        for p in paths:
            ok, why = resolve(data, p)
            if not ok:
                problems.append(why)
        # 模板字符串里引用的 id 也要在页面里：通过 getElementById('x') / querySelector('#x')
        for ref in sorted(set(re.findall(r"getElementById\(['\"]([\w-]+)['\"]\)|querySelector\(['\"]#([\w-]+)['\"]\)", js))):
            name = ref[0] or ref[1]
            if name not in ids:
                problems.append("脚本引用了不存在的 id=%s" % name)

    ext_css = re.findall(r"@import|url\(\s*['\"]?(?:https?:)?//", css)
    if ext_css:
        problems.append("样式引用了外部资源: %s" % ext_css[:3])

    print("ids: %d 个 | 取数路径: %d 条 | css %d 字节 | 产物 %d 字节" % (len(ids), len(paths), len(css.encode("utf-8")), len(html.encode("utf-8"))))
    if problems:
        print("✗ 未通过:")
        for p in problems:
            print("  -", p)
        return 1
    print("✓ 契约检查通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
