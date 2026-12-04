import pytest
from solution04 import _determine_shortest_instruction


@pytest.mark.parametrize(
    "code, length",
    [
        ("rrrr", 1),
        ("rgbrg", 3),
        ("r?brg", 3),
        ("???", 1),
        ("", 0),
    ],
)
def test__determine_shortest_instruction(code: str, length: int):
    assert _determine_shortest_instruction(code) == length
