import pytest

from main import Main


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("5+3", 8),
        ("5-3", 2),
        ("5*3", 15),
        ("5/2", 2.5),
        ("2^3", 8),
        ("7%3", 1),
        ("7$3", 7),
        ("7&3", 3),
        ("5@2", 3.5),
        ("~3", -3),
        ("5!", 120),
        ("123#", 6),
        ("-2^2", -4),
        ("2+-2^2", 6),
        ("2.5+3.7", 6.2),
    ],
)
def test_simple_expressions(expression, expected):
    result = Main(expression).run_calculator()

    assert result == pytest.approx(expected)
