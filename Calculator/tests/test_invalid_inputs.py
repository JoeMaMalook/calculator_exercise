import pytest

from main import Main
from exceptions import InvalidExpressionException


@pytest.mark.parametrize(
    "expression",
    [
        "2*^3",
        "hello_world",
        "",
        "   \t  ",
        ")2+3(",
    ],
)
def test_invalid_inputs(expression):
    with pytest.raises(InvalidExpressionException):
        Main(expression).run_calculator()
