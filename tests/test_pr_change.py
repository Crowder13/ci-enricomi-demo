"""PR 里新增的用例：演示"通过 / 失败 / 参数化"在 PR 页面上的呈现。

第一版故意写坏了 3 个用例（用来演示失败展示）；
现在这一版把它们修好，用来对比"全部通过"时 PR 页面怎么变。
"""

import pytest

from demo.calc import add, mul, percent


def test_pr_mul_pass():
    assert mul(6, 7) == 42


@pytest.mark.parametrize(
    "a,b,expected",
    [(2, 2, 4), (10, -10, 0), (0.1, 0.2, 0.3)],
)
def test_pr_parametrized_pass(a, b, expected):
    assert add(a, b) == pytest.approx(expected)


def test_pr_percent_regression():
    # 修复：期望值改成真实值 25.0
    assert percent(30, 120) == pytest.approx(25.0)


def test_pr_assert_message_demo():
    total = 3
    # 修复：期望值改成 3
    assert total == 3, "这条断言信息只会在失败时出现"


def test_pr_error_demo():
    payload = {"name": "demo"}
    # 修复：改成安全取值，不再抛 KeyError
    assert payload.get("missing_key", {}).get("value") is None
