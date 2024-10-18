from typing import Iterable

import pytest

from algpy_src.algorithms.sorting.quicksort import Quicksort
from algpy_src.base.constants import Comparable


@pytest.fixture()
def qs() -> Quicksort:
    return Quicksort()


def test_quicksort_base(qs: Quicksort) -> None:
    assert qs.name == 'Quicksort'
    assert qs.best_case_time_complexity == 'n * log(n)'
    assert qs.best_case_description == 'precise halving with each pivot'
    assert qs.average_case_time_complexity == 'n * log(n)'
    assert qs.worst_case_time_complexity == 'n^2'
    assert qs.worst_case_description == 'the pivot always chosen as the min/max element'
    assert qs.space_complexity == '1'
    assert qs.get_worst_case_arguments(10) == {'input_instance': range(1, 11), 'descending': True}


def test_worst_case(qs: Quicksort) -> None:
    assert qs.n_comparisons == 0
    assert qs.n_swaps == 0
    worst_case_args = qs.get_worst_case_arguments(10)
    assert qs.run_algorithm(**worst_case_args) == (True, list(range(10, 0, -1)))
    assert qs.n_comparisons == 45
    assert qs.n_swaps == 29
    qs.reset_all_counters()
    assert qs.n_comparisons == 0
    assert qs.n_swaps == 0


@pytest.mark.parametrize(
    ('input_instance', 'descending', 'expected_result', 'expected_n_comparisons', 'expected_n_swaps'),
    [
        pytest.param([], True, [], 0, 0, id='Empty list'),
        pytest.param([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], True, [10, 9, 8, 7, 6, 5, 4, 3, 2, 1], 45, 29, id='Worst case'),
        pytest.param([3, 6, 2, 8, 5, 7, 1, 4], False, [1, 2, 3, 4, 5, 6, 7, 8], 15, 13, id='Best case'),
        pytest.param([1, 1, 1, 1, 1], True, [1, 1, 1, 1, 1], 10, 14, id='Same values descending'),
        pytest.param([1, 1, 1, 1, 1], False, [1, 1, 1, 1, 1], 10, 14, id='Same values ascending'),
        pytest.param((4, 2, 0, 1, 3), True, [4, 3, 2, 1, 0], 7, 5, id='Accepts tuple'),
        pytest.param(range(1, 11), False, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 45, 54, id='Accepts range'),
        pytest.param((lambda x: (i for i in range(1, x)))(11), False, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 45, 54, id='Accepts generator'),
        pytest.param(['a', 'e', 'i', 'o', 'u'], True, ['u', 'o', 'i', 'e', 'a'], 10, 8, id='Accepts comparable strings'),
        pytest.param([(0, 1), (1, 1), (1, 2)], True, [(1, 2), (1, 1), (0, 1)], 3, 3, id='Accepts comparable tuples'),
    ]
)
def test_quicksort_run_algorithm(
        qs: Quicksort, input_instance: Iterable[Comparable], descending: bool, expected_result: list[Comparable],
        expected_n_comparisons: int, expected_n_swaps: int
) -> None:
    assert qs.run_algorithm(input_instance, 0, descending) == (True, expected_result)
    assert qs.n_comparisons == expected_n_comparisons
    assert qs.n_swaps == expected_n_swaps
