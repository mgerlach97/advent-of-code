import pytest
from solution08 import get_char


@pytest.mark.parametrize(
    ("target", "expected"),
    [
        (0, "a"),
        (1, "b"),
        (2, "c"),
        (3, "a"),
        (4, "c"),
        (5, "b"),
        (6, "c"),
        (7, "a"),
        (8, "c"),
        (9, "c"),
        (10, "b"),
        (11, "c"),
    ],
)
def test__get_char(target: int, expected: str):
    assert get_char("abc", target) == expected
