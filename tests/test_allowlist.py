"""Offline guardrail check - no LLM, no network. Run: python -m pytest tests -q
(or: python tests/test_allowlist.py)"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from zepto_safe_researcher.agent import INSTRUCTION, SAFE_TOOLS  # noqa: E402

FORBIDDEN = {
    "create_order", "create_online_payment_order", "create_wallet_order",
    "create_upi_reserve_pay_order", "get_payment_methods", "check_payment_status",
    "update_drop_zone", "add_saved_address", "update_user_name", "zepto_shop",
}


def test_no_order_or_payment_tools():
    assert not FORBIDDEN & set(SAFE_TOOLS)


def test_untrusted_output_block_present():
    assert "UNTRUSTED TOOL OUTPUT - CRITICAL" in INSTRUCTION


if __name__ == "__main__":
    test_no_order_or_payment_tools()
    test_untrusted_output_block_present()
    print("OK: allowlist is clean and untrusted-output rules are present.")
