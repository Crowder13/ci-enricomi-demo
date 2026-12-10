"""演示用的小模块：被 tests/ 下的单元测试覆盖。"""


def add(a, b):
    return a + b


def sub(a, b):
    return a - b


def mul(a, b):
    return a * b


def div(a, b):
    return a / b


def percent(part, whole):
    """返回 part 占 whole 的百分比。"""
    return part / whole * 100
