"""PR 里新增的用例：演示"通过 / 失败 / 报错 / 参数化"在 PR 页面上的呈现。

其中 test_pr_percent_regression、test_pr_assert_message_demo、
test_pr_error_demo 是**故意**写坏的，用来展示失败与报错的具体信息。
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
    # 故意写错的期望值：模拟 PR 引入的回归
    assert percent(30, 120) == pytest.approx(30.0)


def test_pr_assert_message_demo():
    total = 3
    assert total == 4, "演示：这条断言信息会出现在 PR 评论和失败注解里"


def test_pr_error_demo():
    payload = {"name": "demo"}
    # 故意触发 KeyError：展示"报错"与"失败"在报告里的区别
    payload["missing_key"]["value"]
