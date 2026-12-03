import pytest
from solution03 import count_rotated_squares, count_squares


@pytest.mark.parametrize(
    "area, square_count",
    [
        (["...", "...", "..."], 0),
        (["#.#", ".#.", "###"], 1),
        (["##.", "##.", "##."], 2),
        (["###", "...", "###"], 1),
        (["###", "###", "###"], 5),
    ],
)
def test__count_squares(area: list[str], square_count: int):
    assert count_squares(area) == square_count


@pytest.mark.parametrize(
    "area, square_count",
    [
        (["...", "...", "..."], 0),
        (["#.#", ".#.", "###"], 1),
        (["##.", "##.", "##."], 2),
        (["###", "...", "###"], 1),
        (["###", "###", "###"], 6),
    ],
)
def test__count_rotated_squares(area: list[str], square_count: int):
    assert count_rotated_squares(area) == square_count
