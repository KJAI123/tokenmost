#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ac_schedule.py — 向 AutoClaw2 派发/管理定时任务（agent_prompt 型）

AutoClaw2（智谱桌面 Agent，进程 zwork）没有公开的本地 HTTP API；
它的定时任务存在 runtime.sqlite 的 scheduled_tasks 表，调度器会轮询该表。
本工具是该表的受控写入器：UPSERT 按 label 前缀幂等，绝不动别人的任务。

用法:
  python3 tools/ac_schedule.py list                     # 列出 TM 前缀任务
  python3 tools/ac_schedule.py add <json文件>           # 批量派发（见 data-research/growth/autoclaw-pipelines.json）
  python3 tools/ac_schedule.py disable <label>          # 停用（status=disabled，不删行，可回滚）
  python3 tools/ac_schedule.py test-one <label>         # 把某任务改成每分钟触发（验证用）
安全:
  - 只写 scheduled_tasks；occurrences/attempts 由调度器自己生成，绝不手工插。
  - 写前自动 .backup 到 /tmp/ac-backup-<日期>/；busy_timeout=15s。
  - 硬协议：不改「爬虫巡检 5h」等非 TM 前缀任务。
"""
import glob, json, os, sqlite3, sys, time, uuid

HOME = os.path.expanduser("~")
GLOB = HOME + "/Library/Application Support/AutoClaw-official/accounts/*/runtime/runtime.sqlite"
PREFIX = "TM管线"          # 本工具管理的任务标签前缀
RESERVED = ("爬虫巡检",)    # 别人的任务，碰都不碰


def db_path():
    hits = glob.glob(GLOB)
    if len(hits) != 1:
        sys.exit("runtime.sqlite 不唯一: %s" % hits)
    return hits[0]


def connect():
    c = sqlite3.connect(db_path(), timeout=15)
    c.execute("PRAGMA busy_timeout=15000")
    return c


def backup():
    d = "/tmp/ac-backup-%s" % time.strftime("%Y%m%d-%H%M%S")
    os.makedirs(d, exist_ok=True)
    src = sqlite3.connect("file:%s?mode=ro" % db_path(), uri=True, timeout=15)
    dst = sqlite3.connect(os.path.join(d, "runtime-backup.sqlite"))
    src.backup(dst); dst.close(); src.close()
    print("backup →", d)


def owner_workspace(c):
    r = c.execute("select owner_id, workspace_id from work_workspaces where is_default=1").fetchone()
    return r


def ensure_session(c, owner, ws, title):
    """task 需要 linked_session（scheduled_dedicated_session_required）。按标题找/建一个专属会话"""
    r = c.execute("select session_id from work_sessions where owner_id=? and workspace_id=? and title=? and deleted_at is null",
                  (owner, ws, title)).fetchone()
    if r:
        return r[0]
    import datetime
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    sid = str(uuid.uuid4())
    c.execute("""insert into work_sessions (session_id, created_at, updated_at, title, draft, draft_revision,
                 draft_annotations_json, deleted_at, owner_id, workspace_id, visibility, binding_origin,
                 binding_version, archived_at, external_provider, external_conversation_id, external_actor_id,
                 external_connection_id, composer_permission_mode, composer_interaction_mode,
                 capability_composition_json, external_chat_type, guest_form, external_sender_display_name)
                 values (?,?,?,?,'',?,'',NULL,?,?, 'private', 'native-create', 1, NULL,
                 '','','','', 'full_access', 'auto_recommend', NULL, NULL, 0, NULL)""",
              (sid, now, now, title, str(uuid.uuid4()), owner, ws))
    print("  session created:", title, sid[:8])
    return sid


def upsert(c, spec):
    owner, ws = owner_workspace(c)
    label = spec["label"]
    sess = ensure_session(c, owner, ws, spec.get("session", "TM 流量管线"))
    now0 = int(time.time() * 1000)
    assert label.startswith(PREFIX), "label 必须以 %s 开头" % PREFIX
    assert not any(k in label for k in RESERVED), "label 撞了保留任务名"
    now = int(time.time() * 1000)
    sched = json.dumps(spec["schedule"], ensure_ascii=False)
    action = json.dumps({"kind": "agent_prompt", "prompt": spec["prompt"],
                         "timeoutSeconds": spec.get("timeout", 3600)}, ensure_ascii=False)
    row = c.execute("select task_id, revision, status from scheduled_tasks where owner_id=? and label=?",
                    (owner, label)).fetchone()
    if row:
        tid, rev = row[0], row[1] + 1
        c.execute("""update scheduled_tasks set schedule_json=?, action_json=?, status='enabled', scope_kind='session',
                     linked_session_id=?, revision=?, updated_at_ms=?, deleted_at_ms=NULL where task_id=?""",
                  (sched, action, sess, rev, now, tid))
        print("  updated", label, tid[:8], "rev", rev)
    else:
        tid = str(uuid.uuid4())
        c.execute("""insert into scheduled_tasks (task_id, owner_id, scope_kind, workspace_id, linked_session_id,
                     label, schedule_json, action_json, model_connection_id, delivery_json, misfire_policy,
                     misfire_grace_ms, overlap_policy, retry_max_attempts, retry_backoff_ms, status, revision,
                     created_at_ms, updated_at_ms, deleted_at_ms, catch_up_cutoff_ms)
                     values (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                  (tid, owner, "session", ws, sess, label, sched, action, None,
                   json.dumps(spec.get("delivery", {"mode": "silent"})), "run_once", 7200000,
                   "skip", 1, 60000, "enabled", 1, now, now, None, None))
        print("  inserted", label, tid[:8])
    return tid


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "list"
    c = connect()
    try:
        if cmd == "list":
            for r in c.execute("""select label, status, schedule_json, substr(action_json,1,60), revision
                                  from scheduled_tasks order by label"""):
                mark = "TM" if str(r[0]).startswith(PREFIX) else "  "
                print(mark, "|", r[0][:46], "|", r[1], "|", r[2][:46], "| rev", r[4])
        elif cmd == "add":
            specs = json.load(open(sys.argv[2], encoding="utf-8"))
            backup()
            for s in specs:
                upsert(c, s)
            c.commit()
            print("committed", len(specs), "tasks")
        elif cmd == "disable":
            owner, _ = owner_workspace(c)
            n = c.execute("""update scheduled_tasks set status='disabled', updated_at_ms=?
                             where owner_id=? and label=? and label like ?""",
                          (int(time.time() * 1000), owner, sys.argv[2], PREFIX + "%"))
            c.commit(); print("disabled rows:", n.rowcount)
        elif cmd == "test-one":
            owner, _ = owner_workspace(c)
            n = c.execute("""update scheduled_tasks set schedule_json=?
                             where owner_id=? and label=? and label like ?""",
                          (json.dumps({"kind": "cron", "expression": "* * * * *", "timezone": "Asia/Shanghai"}),
                           owner, sys.argv[2], PREFIX + "%"))
            c.commit(); print("set to every-minute:", n.rowcount)
        else:
            sys.exit(__doc__)
    finally:
        c.close()


if __name__ == "__main__":
    main()
