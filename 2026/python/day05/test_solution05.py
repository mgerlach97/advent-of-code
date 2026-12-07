import pytest
from solution05 import calculate, use_button


@pytest.mark.parametrize(
    "combination, expected",
    [
        # Basic number construction
        (["1"], 1),
        (["0"], 0),
        (["1", "2", "3"], 123),
        (["12", "34"], 1234),
        (["[1]", "[2]", "[3]"], 123),
        # Multiplication
        (["5", "*2"], 10),
        (["5", "2", "*3"], 156),
        (["0", "*10"], 0),
        (["5", "*0"], 0),
        (["5", "*-2"], -10),
        # Integer division
        (["10", "/2"], 5),
        (["15", "/2"], 7),
        (["100", "/10"], 10),
        (["5", "/2"], 2),
        (["5", "/-2"], -3),
        # String replacement
        (["123", "2->9"], 193),
        (["123", "1->4"], 423),
        (["111", "1->2"], 222),
        (["123", "4->5"], 123),
        (["100", "0->9"], 199),
        # Octal conversion
        (["8", "oct"], 10),
        (["10", "oct"], 12),
        (["64", "oct"], 100),
        (["0", "oct"], 0),
        (["255", "oct"], 377),
        # Backspace
        (["123", "bksp"], 12),
        (["10", "bksp"], 1),
        (["9", "bksp"], 0),
        (["1", "bksp"], 0),
        (["0", "bksp"], 0),
        # Combined operations
        (["2", "3", "*2"], 46),
        (["1", "0", "/2"], 5),
        (["1", "2", "3", "bksp"], 12),
        (["1", "2", "3", "oct"], 173),
        (["1", "2", "3", "2->9"], 193),
        (["5", "*2", "/5"], 2),
        (["1", "0", "bksp", "5"], 15),
        # Bracket handling
        (["[5]", "[*2]"], 10),
        (["[1]", "[2]", "[bksp]"], 1),
        (["[8]", "[oct]"], 10),
    ],
)
def test_calculate(combination, expected):
    assert calculate(combination) == expected


@pytest.mark.parametrize(
    "result, button, expected",
    [
        # Multiplication
        (5, "[*2]", 10),
        (0, "[*10]", 0),
        (7, "[*3]", 21),
        # Integer division
        (10, "[/2]", 5),
        (9, "[/2]", 4),
        (0, "[/5]", 0),
        # String replacement
        (123, "[2->9]", 193),
        (111, "[1->5]", 555),
        # Octal conversion
        (8, "[oct]", 10),
        (10, "[oct]", 12),
        (64, "[oct]", 100),
        (0, "[oct]", 0),
        # Backspace
        (123, "[bksp]", 12),
        (10, "[bksp]", 1),
        (5, "[bksp]", 0),
        (0, "[bksp]", 0),
        # Digit appending
        (12, "[3]", 123),
        (0, "[5]", 5),
        (123, "[0]", 1230),
        (0, "[0]", 0),
        (12, "[4]", 124),
    ],
)
def test_use_button(result, button, expected):
    assert use_button(result, button) == expected


def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        use_button(10, "[/0]")
