import pytest

from day02.solution02 import calculate_distance


@pytest.mark.parametrize(
    "ci, di, dist",
    [
        (0, 0, 6),
        (0, 1, 1),
        (1, 0, 5),
        (5, 0, 1),
        (2, 5, 3),
        (5, 2, 3),
    ],
)
def test__calculate_distance(ci: int, di: int, dist: int):
    assert calculate_distance(current_index=ci, destination_index=di) == dist
