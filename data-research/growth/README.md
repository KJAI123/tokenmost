# TM 流量管线（AutoClaw 代跑）

- 派单定义：`autoclaw-pipelines.json`（21 条 cron 任务，写入 AutoClaw2 的 scheduled_tasks 表，label 前缀 `TM管线`）
- **已停用**：TM管线04-知乎想法1条（12-04 老板令「想法不要发了，注意一下风控」；库里该行 status=disabled 留作墓碑，定义已移除，不要再用 add 派回）
- **知乎 4 条（01/02/03/05）为处罚后保守节奏**：每天最多一个知乎动作、发布前账号预检、冷却期至 12-11 不提站名不放链接；发布器自带硬闸（单次 ≤2 题、首败即停）
- 派单工具：`tools/ac_schedule.py`（list / add / disable / test-one；写前自动备份 runtime.sqlite 到 /tmp/ac-backup-*/）
- 运行日志：`pipelines-log.md`（各管线每轮追加一行）
- 周报：`growth-weekly-*.json`（TM19 每周日产出）
- 首发日期：2026-12-04；基线：近 7 天 2,391 会话（日均 342），100 倍目标 ≈3.4 万/天
- 改管线：改 json 后 `python3 tools/ac_schedule.py add data-research/growth/autoclaw-pipelines.json`（按 label UPSERT）
- 停某条：`python3 tools/ac_schedule.py disable "TM管线06-掘金日更"`
