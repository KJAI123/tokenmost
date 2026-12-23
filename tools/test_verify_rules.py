#!/usr/bin/env python3
"""tools/verify_rules.py 与 sync.py 每日核验相关函数的单元测试（零 token，不联网）。
用法：python3 tools/test_verify_rules.py"""
import datetime
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sync  # noqa: E402
import verify_rules as vr  # noqa: E402

FILLER = "模型服务 快速开始 计费说明 常见问题 " * 40  # 把正文撑过壳页阈值，内容本身不含锚点


def deal(**kw):
    base = {"id": "t", "value": "", "token_quota": [], "published": True, "verify_status": "verified"}
    base.update(kw)
    return base


class EvidenceContinuityTests(unittest.TestCase):
    def test_two_observations_must_cover_same_terms(self):
        d = deal(verify_by="manual", verified_at="2026-12-20T16:30:00+08:00")
        a, b = {"url": "https://example.org", "quote": "10 credits"}, {"url": "https://example.org", "quote": "20 credits"}
        first = sync.check_basis(d, [a, b])
        check = {"fail_basis": first, "fail_streak": 1}
        self.assertEqual(sync.next_failure_count(check, d, sync.check_basis(d, [b, a])), 2)
        for changed in (dict(b, quote="21 credits"), dict(b, via="browser"), dict(b, url=b["url"] + "/update")):
            self.assertEqual(sync.next_failure_count(check, d, sync.check_basis(d, [a, changed])), 1)
        newer = dict(d, verified_at="2026-12-21T16:30:00+08:00")
        self.assertEqual(sync.next_failure_count(check, newer, sync.check_basis(newer, [a, b])), 1)
        auto = dict(d, verify_by="auto")
        self.assertEqual(sync.check_basis(auto, [b]), sync.check_basis(dict(auto, verified_at="later"), [b]))

    def test_legacy_streak_requires_new_manual_review(self):
        old = {"fail_streak": 2, "at": "2026-12-15T16:06:31Z"}
        d = deal(verify_by="manual", verified_at="2026-12-20T16:30:00+08:00")
        self.assertEqual(sync.next_failure_count(old, d, "new"), 1)
        self.assertEqual(sync.next_failure_count(dict(old, fail_streak=1), d, "new"), 2)
        for other in (dict(d, verify_by="auto"), dict(d, verified_at="2026-12-15T17:00:00+08:00"), dict(d, verified_at="")):
            self.assertEqual(sync.next_failure_count(old, other, "new"), 3)

    def test_missing_static_quote_is_the_reported_failure(self):
        browser = {"quote":"rendered", "via":"browser"}
        verdict, detail = vr.check_quote([browser, {"quote":"static quote"}], FILLER)
        self.assertEqual(verdict, "fail")
        self.assertIn("static quote", detail)
        self.assertEqual(vr.check_quote([browser], FILLER)[0], "unknown")


class NormTests(unittest.TestCase):
    def test_digit_groups_quotes_and_whitespace(self):
        self.assertEqual(vr.norm("1,000 元  \n 2 000 “免费”"), "1000 元 2000 \"免费\"")

    def test_quote_and_page_normalize_the_same_way(self):
        # 页面里相邻两个数之间是多个空白（表格单元格），引句里是单个空格：两边必须得到同一结果
        page = vr.page_text("<td>Copilot Pro</td><td>$10 USD</td> <td>1000</td>\n<td>500</td> <td>1500</td>")
        self.assertIn(vr.norm("Copilot Pro $10 USD 1000 500 1500"), page)
        self.assertEqual(vr.norm(vr.norm("标准成员 200 20000 200w")), vr.norm("标准成员 200 20000 200w"))  # 幂等
        self.assertEqual(vr.page_text("<p>a<script>var x=1;</script>&amp; b</p>"), "a & b")


class AnchorTests(unittest.TestCase):
    def test_single_digits_and_empty_are_skipped(self):
        self.assertEqual(vr.anchors_of(deal(value="GPT-6 有 1M 上下文，3 天")), [])

    def test_value_and_quota_anchors(self):
        a = vr.anchors_of(deal(value="每月 2,000 积分", token_quota=[{"amount": 100000000, "unit": "tokens"}, {"amount": 0.5, "unit": "USD"}]))
        self.assertEqual([x[0] for x in a], ["2,000", "100000000 tokens", "0.5 USD"])
        self.assertIn("1亿", a[1][1])
        self.assertEqual([x[2] for x in a], [False, True, True])


class QuoteTests(unittest.TestCase):
    def test_pass_missing_shell_and_ended(self):
        ev = [{"quote": "注册即得 200 Credits"}]
        self.assertEqual(vr.check_quote(ev, FILLER + "注册即得 200 Credits")[0], "pass")
        verdict, detail = vr.check_quote(ev, FILLER + "注册即得 100 Credits")
        self.assertEqual((verdict, "未在源页出现" in detail), ("fail", True))
        self.assertEqual(vr.check_quote(ev, "注册即得 200 Credits")[0], "unknown")  # 壳页：判不了，不是不通过
        self.assertEqual(vr.check_quote(ev, FILLER + "注册即得 200 Credits（活动已结束）")[0], "fail")
        self.assertEqual(vr.check_quote(ev, "活动已结束 " + FILLER + " 注册即得 200 Credits")[0], "pass")  # 结束字样离得远不算
        self.assertEqual(vr.check_quote([], FILLER), ("unknown", "没有原文证据句"))


class AnchorCheckTests(unittest.TestCase):
    def test_pass_requires_every_structured_anchor(self):
        d = deal(value="每月 2,000 积分，另有 50 积分/日", token_quota=[{"amount": 2000, "unit": "credits"}])
        self.assertEqual(vr.check_anchors(d, FILLER + "Plan base credits 2000, daily 50")[0], "pass")
        verdict, detail = vr.check_anchors(d, FILLER + "Plan base credits 2000")
        self.assertEqual((verdict, "锚点未命中 1/3" in detail), ("fail", True))

    def test_unknown_cases(self):
        self.assertEqual(vr.check_anchors(deal(value="支持 Claude Code"), FILLER)[0], "unknown")
        self.assertEqual(vr.check_anchors(deal(value="200 积分"), "200 积分")[0], "unknown")

    def test_ended_phrase_next_to_anchor_fails(self):
        d = deal(value="100 小时 GPU")
        self.assertEqual(vr.check_anchors(d, FILLER + "100 小时 GPU 已结束")[0], "fail")
        self.assertEqual(vr.check_anchors(d, "已结束 " + FILLER + " 100 小时 GPU")[0], "pass")


class CheckDealTests(unittest.TestCase):
    def test_evidence_wins_over_anchors_and_missing_page(self):
        d = deal(value="合计 9000 积分", evidence=[{"url": "https://a", "quote": "各领 3000 积分"}])
        self.assertEqual(vr.check_deal(d, [("https://a", FILLER + "各领 3000 积分")])["verdict"], "pass")
        self.assertEqual(vr.check_deal(d, [("https://a", None)])["verdict"], "unknown")
        self.assertEqual(vr.check_deal(d, [("https://a", FILLER)]), {"verdict": "fail", "how": "quote", "url": "https://a",
                                                                   "detail": "原文证据句未在源页出现：「各领 3000 积分」"})

    def test_anchor_fallback_tries_pages_in_order(self):
        d = deal(value="每月 2,000 积分")
        pages = [("https://shell", "2000"), ("https://real", FILLER + "每月共 2000 积分")]
        self.assertEqual(vr.check_deal(d, pages)["url"], "https://real")
        pages = [("https://shell", "2000"), ("https://real", FILLER + "没有这个数")]
        self.assertEqual(vr.check_deal(d, pages)["verdict"], "fail")  # 实页对不上时，壳页的「判不了」不能盖过去
        self.assertEqual(vr.check_deal(d, [("https://a", None)])["verdict"], "unknown")

    def test_browser_quote_missing_in_static_text_is_unknown(self):
        d = deal(evidence=[{"url": "https://js", "quote": "签到每日 100 算力", "via": "browser"}])
        r = vr.check_deal(d, [("https://js", FILLER)])
        self.assertEqual((r["verdict"], "浏览器渲染" in r["detail"]), ("unknown", True))   # 静态抓取对不上 ≠ 活动没了
        self.assertEqual(vr.check_deal(d, [("https://js", FILLER + "签到每日 100 算力")])["verdict"], "pass")
        self.assertEqual(vr.check_deal(d, [("https://js", FILLER + "签到每日 100 算力（活动已结束）")])["verdict"], "fail")
        d["evidence"].append({"url": "https://js", "quote": "邀请得 5000 算力"})
        self.assertEqual(vr.check_deal(d, [("https://js", FILLER)])["verdict"], "fail")  # 同页还有静态句对不上 → 不通过

    def test_unknown_reasons_are_reported(self):
        d = deal(evidence=[{"url": "https://a", "quote": "每月 2000 积分"}])
        self.assertEqual(vr.check_deal(d, [("https://a", None)])["detail"], "证据页抓不到")
        self.assertIn("壳页", vr.check_deal(d, [("https://a", "2000 积分")])["detail"])


class SyncHelperTests(unittest.TestCase):
    def test_judged_today_counts_only_pass_or_fail_on_beijing_day(self):
        morning = {"at": "2026-12-11T22:30:00Z", "verdict": "pass"}   # 北京时间 12-12 06:30
        self.assertTrue(sync.judged_today(morning, datetime.date(2026, 12, 12)))
        self.assertFalse(sync.judged_today(morning, datetime.date(2026, 12, 13)))  # 第二天重新核
        self.assertFalse(sync.judged_today(dict(morning, verdict="unknown"), datetime.date(2026, 12, 12)))  # 判不了：当天补抓
        self.assertFalse(sync.judged_today({}, datetime.date(2026, 12, 12)))
        self.assertFalse(sync.judged_today(None, datetime.date(2026, 12, 12)))
        self.assertFalse(sync.judged_today({"at": "bad", "verdict": "pass"}, datetime.date(2026, 12, 12)))

    def test_verified_on_is_beijing_calendar_day(self):
        d = {"verified_at": "2026-12-11T17:30:00Z"}  # 北京时间已是 12-12 01:30
        self.assertTrue(sync.verified_on(d, datetime.date(2026, 12, 12)))
        self.assertFalse(sync.verified_on(d, datetime.date(2026, 12, 11)))
        self.assertFalse(sync.verified_on({"verified_at": "not-a-date"}, datetime.date(2026, 12, 12)))
        self.assertEqual(sync.days_since("2026-12-01T00:00:00Z", now=datetime.datetime(2026, 12, 12, tzinfo=datetime.timezone.utc)), 11)
        self.assertIsNone(sync.days_since(None))

    def test_review_queue_sections(self):
        deals = [
            {"id": "stale-1", "provider": "P", "published": True, "verify_status": "stale", "stale_reason": "源页变了"},
            {"id": "old", "provider": "P", "published": True, "verify_status": "verified", "verified_at": "2026-01-01T00:00:00Z"},
            {"id": "thin", "provider": "P", "published": True, "verify_status": "verified", "verified_at": sync.NOW_ISO},
            {"id": "warn", "provider": "P", "published": True, "verify_status": "verified", "type": "warning", "verified_at": "2026-01-01T00:00:00Z", "reviewed_at": "2026-01-01T00:00:00Z"},
            {"id": "draft", "published": False, "notes": "🤖 草稿", "value": "x", "url": "https://d"},
        ]
        checks = {"old": {"verdict": "unknown", "detail": "锚点对不上（未开 auto_verify，不降级）：少 9000"},
                  "thin": {"verdict": "unknown", "detail": "条目没有可用数字锚点"},
                  "moved": {"verdict": "fail", "fail_streak": 1, "detail": "原文证据句未在源页出现"}}
        deals.append({"id": "moved", "provider": "P", "published": True, "verify_status": "verified",
                      "verified_at": sync.NOW_ISO, "evidence": [{"url": "https://a", "quote": "q"}]})
        q = sync.review_items(deals, {}, {}, checks, 14)
        self.assertEqual(sum(x.startswith("- **待复核**") for x in q), 1)
        self.assertEqual(sum("疑似已变" in x and "`moved`" in x for x in q), 1)  # 第一次对不上：还挂着已核验，但要人当天看到
        self.assertEqual(sum("RSS 草稿" in x for x in q), 1)
        self.assertEqual(sum("即将超期" in x and "`old`" in x for x in q), 1)
        self.assertEqual(sum("待补证据" in x and "`old`" in x for x in q), 1)   # 已核验但没有原文句、锚点对不上
        self.assertEqual(sum("待补证据" in x and "`warn`" in x for x in q), 0)  # warning 类不参与
        self.assertEqual(sum("到期人工复看" in x and "`warn`" in x for x in q), 1)


if __name__ == "__main__":
    unittest.main()
