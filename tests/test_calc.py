"""基线用例：全部通过，作为 main 上的"绿色"起点。"""

import pytest

from demo.calc import add, div, mul, percent, sub


@pytest.mark.parametrize(
    "a,b,expected",
    [(1, 2, 3), (0, 0, 0), (-1, 1, 0), (2.5, 0.5, 3.0)],
)
def test_add(a, b, expected):
    assert add(a, b) == pytest.approx(expected)


@pytest.mark.parametrize(
    "a,b,expected",
    [(3, 1, 2), (0, 0, 0), (-1, -1, 0)],
)
def test_sub(a, b, expected):
    assert sub(a, b) == pytest.approx(expected)


def test_mul():
    assert mul(3, 4) == 12
    assert mul(-2, 5) == -10


def test_div():
    assert div(10, 4) == pytest.approx(2.5)


def test_div_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        div(1, 0)


def test_percent():
    assert percent(1, 4) == pytest.approx(25.0)
    assert percent(50, 200) == pytest.approx(25.0)


@pytest.mark.skip(reason="演示：skip 用例在 PR 报告里的展示")
def test_skipped_demo():
    assert True


@pytest.mark.xfail(reason="演示：xfail 用例在 PR 报告里的展示")
def test_xfail_demo():
    assert percent(10, 100) == 50.0
