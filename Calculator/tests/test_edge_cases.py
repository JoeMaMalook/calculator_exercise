import pytest

from main import Main
from exceptions import MathErrorException


@pytest.mark.parametrize(
    "expression",
    [
        "10/0",
        "5/(3-3)",
        "10%0",
        "(-4)!",
        "(3.5)!",
        "0^-2",
        "(-2)^0.5",
    ],
)
def test_math_errors(expression):
    with pytest.raises((MathErrorException, ZeroDivisionError, ValueError)):
        Main(expression).run_calculator()


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("20/4*2", 10),
        ("10-3-2", 5),
        ("---5", -5),
        ("----5", 5),
        ("~(-3)", 3),
        ("-(~3)", 3),
        ("(3!)!", 720),
        ("(((2+3)))", 5),
        ("2^3^2", 64),
        ("0!", 1),
        ("2^3!", 64),
        ("123##", 6),
        ("999#", 27),
        ("-10$-5", -10),
        ("-10&-5", 5),
        ("-4@2", -3),
        (".5+.5", 1),
        ("5.+5.", 10),
        ("(-2)^3", -8),
        ("(-2)^4", 16),
    ],
)
def test_edge_cases(expression, expected):
    result = Main(expression).run_calculator()

    assert result == pytest.approx(expected)
