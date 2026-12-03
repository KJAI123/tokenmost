# TM 流量管线（AutoClaw 代跑）

- 派单定义：`autoclaw-pipelines.json`（22 条 cron 任务，写入 AutoClaw2 的 scheduled_tasks 表，label 前缀 `TM管线`）
- 派单工具：`tools/ac_schedule.py`（list / add / disable / test-one；写前自动备份 runtime.sqlite 到 /tmp/ac-backup-*/）
- 运行日志：`pipelines-log.md`（各管线每轮追加一行）
- 周报：`growth-weekly-*.json`（TM19 每周日产出）
- 首发日期：2026-12-04；基线：近 7 天 2,391 会话（日均 342），100 倍目标 ≈3.4 万/天
- 改管线：改 json 后 `python3 tools/ac_schedule.py add data-research/growth/autoclaw-pipelines.json`（按 label UPSERT）
- 停某条：`python3 tools/ac_schedule.py disable "TM管线06-掘金日更"`
