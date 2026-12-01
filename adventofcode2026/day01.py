from collections import Counter
from functools import reduce
from operator import mul

from common import lines_as_1d_ints

def find_most_common_multiplied(inp):
    c = Counter(lines_as_1d_ints(inp))
    return reduce(mul, tuple(e[0] for e in c.most_common(3)), 1)


def find_least_common_multiplied(inp):
    c = Counter(lines_as_1d_ints(inp))
    return reduce(mul, tuple(e[0] for e in c.most_common()[:-3-1:-1]), 1)


def test_find_most_common_multiplied():
    assert find_most_common_multiplied('input/01.test') == 186276


def test_find_least_common_multiplied():
    assert find_least_common_multiplied('input/01.test') == 193050


if __name__ == '__main__':
    print(find_most_common_multiplied('input/01'))
    print(find_least_common_multiplied('input/01'))