# TM 流量管线运行日志（AutoClaw 每日自动追加，倒序查看用 tail）

> 派单定义：data-research/growth/autoclaw-pipelines.json（22 条，tools/ac_schedule.py 下发）
> 基线（12-04 实测）：近 7 完整天会话 2,391（日均 ≈342）；12-03=296，对 500/天缺口 204；100 倍目标≈日均 3.4 万
> 归因纪律：观察不当事因（growth-traffic-ops），来源拆解每周 TM19 归因

（由管线自动追加，格式：`<日期时间> <管线ID> <一行结果>`）
2026-12-04 06:52 TM14 build_guides/build_discovery/build_seo 三脚本跑通；verified.xml/sitemap.xml/llms.txt 已刷新(06:51)，rss.xml 归 sync/check 本管线不写(本地仍12-03 21:52)；线上3文件均200可达，verified/sitemap线上为06:00版，本轮重建待auto-sync部署
2026-12-04 06:53 TM14 三脚本跑通；verified.xml/sitemap.xml/llms.txt 已刷新(06:53)，rss.xml 归 sync/check 本管线不写(本地12-03 21:52)；线上3文件200可达，verified/sitemap线上仍06:00版(06:51/06:53两轮重建待auto-sync部署)
