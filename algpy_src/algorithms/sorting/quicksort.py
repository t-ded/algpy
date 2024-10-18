from typing import Iterable, Any

from algpy_src.algorithms.base.algorithm_properties import SortingAlgorithmProperties, AlgorithmFamily
from algpy_src.algorithms.sorting.sorting_algorithm import SortingAlgorithm
from algpy_src.base.constants import Comparable, VERBOSITY_LEVELS
from algpy_src.base.utils import print_problem_instance


class Quicksort(SortingAlgorithm):

    def __init__(self):
        super().__init__()

    @property
    def algorithm_properties(self) -> SortingAlgorithmProperties:
        return SortingAlgorithmProperties(
            name='Quicksort',
            algorithm_family=AlgorithmFamily.SORTING,
            is_deterministic=True,
            best_case_time_complexity='n * log(n)',
            best_case_description='precise halving with each pivot',
            average_case_time_complexity='n * log(n)',
            worst_case_time_complexity='n^2',
            worst_case_description='the pivot always chosen as the min/max element',
            space_complexity='1',
            is_stable=False,
        )

    def get_worst_case_arguments(self, input_size: int) -> dict[str, Any]:
        """
        Generates a sorted range of integers from 1 to input_size and descending keyword argument as True.

        Parameters
        ----------
        input_size : int
            Size of the range to generate.

        Returns
        -------
        run_algorithm_kwargs : dict[str, Any]
            A dictionary with keyword arguments for the input_instance and descending parameters of the run_algorithm method.
        """
        return {'input_instance': range(1, input_size + 1), 'descending': True}

    def run_algorithm(self, input_instance: Iterable[Comparable], verbosity_level: VERBOSITY_LEVELS = 0, descending: bool = True,
                      *args: Any, **kwargs: Any) -> tuple[bool, list[Comparable]]:
        """
        Run function of the quicksort algorithm, basically a wrapper around the main recursive core.
        The algorithm is implemented inplace, resulting in constant auxiliary memory usage.

        Parameters
        ----------
        input_instance : Iterable[Comparable]
            Iterable input instance of comparable objects to run the sorting algorithm on.
            It is copied and then returned as a sorted list.
        verbosity_level : int (default 0)
            Select the amount of information to print throughout run of the algorithm.
            One of 0, 1, 2 with 0 referring to no printing, 1 leading to print of the iterable before and after and 2 meaning print after every swap.
        descending : bool (default True)
            Whether to sort in descending order.
            Note that the algorithm is built in an unstable manner, so that the relative order of items with equal value may not remain intact.
        args : Any
            Additional arguments passed to the running function.
        kwargs : Any
            Additional keyword arguments passed to the running function.

        Returns
        -------
        result : tuple[bool, list[Comparable]]
            Returns boolean value representing whether the algorithm terminated successfully (always True in this case) and List copy of the given input instance iterable sorted in the required order.
        """
        self.reset_all_counters()
        input_list: list[Comparable] = list(input_instance)
        print_problem_instance(input_list, verbosity_level, 1)
        self._quicksort(input_list, 0, len(input_list) - 1, verbosity_level, descending)
        print_problem_instance(input_list, verbosity_level, 1)
        return True, input_list

    def _quicksort(self, input_list: list[Comparable], low: int, high: int, verbosity_level: VERBOSITY_LEVELS = 0, descending: bool = True) -> list[Comparable]:
        """
        The main recursive run function of the quicksort algorithm.
        Pivot index is found and the input is sorted to the left and to the right of the pivot separately.

        Parameters
        ----------
        input_list : list[Comparable]
            List that is being sorted.
        low : int
            Lower index of the pivot.
        high : int
            Higher index of the pivot.
        verbosity_level : int (default 0)
            Select the amount of information to print throughout run of the algorithm.
            One of 0, 1, 2 with 0 referring to no printing, 1 leading to print of the iterable before and after and 2 meaning print after every swap.
        descending : bool (default True)
            Whether to sort in descending order.
            Note that the algorithm is built in an unstable manner, so that the relative order of items with equal value may not remain intact.

        Returns
        -------

        """
        if low >= high or low < 0:
            return input_list

        pivot_index = self._partition(input_list, low, high, verbosity_level, descending)
        self._quicksort(input_list, low, pivot_index - 1, verbosity_level, descending)
        self._quicksort(input_list, pivot_index + 1, high, verbosity_level, descending)
        return input_list

    def _partition(self, input_list: list[Comparable], low: int, high: int, verbosity_level: VERBOSITY_LEVELS = 0, descending: bool = True) -> int:
        """
        Helper function to find index of the pivot.

        Parameters
        ----------
        input_list : list[Comparable]
            List that is being sorted.
        low : int
            Lower index of the pivot.
        high : int
            Higher index of the pivot.
        verbosity_level : int (default 0)
            Select the amount of information to print throughout run of the algorithm.
            One of 0, 1, 2 with 0 referring to no printing, 1 leading to print of the iterable before and after and 2 meaning print after every swap.
        descending : bool (default True)
            Whether to sort in descending order.
            Note that the algorithm is built in an unstable manner, so that the relative order of items with equal value may not remain intact.

        Returns
        -------
        pivot_index : int
            The index of the pivot.
        """
        pivot = input_list[high]
        temp_pivot = low

        for j in range(low, high):
            self.increment_n_comparisons()
            if (input_list[j] <= pivot and not descending) or (input_list[j] >= pivot and descending):
                input_list[temp_pivot], input_list[j] = input_list[j], input_list[temp_pivot]
                temp_pivot += 1
                self.increment_n_swaps()
                print_problem_instance(input_list, verbosity_level, 2)

        input_list[temp_pivot], input_list[high] = input_list[high], input_list[temp_pivot]
        self.increment_n_swaps()
        return temp_pivot


