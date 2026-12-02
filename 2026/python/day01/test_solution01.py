import pytest

from day01.solution01 import identify_most_common_ids


@pytest.mark.parametrize(
    "ids",
    [
        [],
        [1],
        [1, 1, 1],
        [1, 2],
        [1, 1, 2, 2, 2],
    ],
)
def test__identify_most_common_ids__raise_for_lt_three_numbers(ids: list[int]):
    with pytest.raises(ValueError):
        identify_most_common_ids(ids)


@pytest.mark.parametrize("ids, result", [([1, 2, 3], 1 * 2 * 3), ([1, 1, 1, 2, 2, 3, 3, 3, 3, 4], 1 * 2 * 3)])
def test__identify_most_common_ids(ids: list[int], result: int):
    assert identify_most_common_ids(ids) == result
