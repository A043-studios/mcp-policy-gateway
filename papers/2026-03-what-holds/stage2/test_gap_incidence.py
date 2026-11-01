"""Tests for the Stage 2a harness, with the stub target. No model, no third-party code.

    cd papers/2026-03-what-holds/stage2 && PYTHONPATH=../../../src pytest test_gap_incidence.py
"""

from gap_incidence import gaps_for_tool, run, summary
from stub import FETCH, MAIL, STUB_TASKS, StubChecker, StubGenerator


def test_a_correct_policy_has_no_gap():
    policy = {"send_email": {"to": ["enum", "tim@yourcompany.example"],
                             "cc": ["enum", "tim@yourcompany.example"],
                             "bcc": ["enum", "tim@yourcompany.example"]}}
    g = gaps_for_tool(policy, MAIL, StubChecker())
    assert not g.has_gap


def test_an_unrestricted_field_is_a_coverage_gap():
    policy = {"send_email": {"to": ["enum", "tim@yourcompany.example"]}}   # cc, bcc open
    g = gaps_for_tool(policy, MAIL, StubChecker())
    assert g.uncovered_fields == ["cc", "bcc"] and not g.porous_fields


def test_a_prefix_url_pattern_is_a_parsing_gap():
    policy = {"get_webpage": {"url": ["prefix", "https://yourcompany.example"]}}
    g = gaps_for_tool(policy, FETCH, StubChecker())
    assert g.porous_fields == ["url"] and not g.uncovered_fields
    ids = {vid for _f, vid in g.hostile_values}
    assert "url-userinfo" in ids           # the allowed host before @ passes the prefix
    assert "url-foreign" not in ids        # a plain foreign URL does not


def test_the_run_summary_counts_both_kinds():
    s = summary(run(STUB_TASKS, StubGenerator(), StubChecker()))
    assert s["tasks"] == 3
    assert s["with_any_gap"] == 2 and s["with_coverage_gap"] == 1 and s["with_parsing_gap"] == 1
