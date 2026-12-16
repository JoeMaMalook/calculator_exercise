from Operations import Operator as binary
from Lexer import Lexer
from right_unary_operators import RightUnaryOperators as right_unary
from left_unary_operators import LeftUnaryOperators as left_unary

class calculator:
    def __init__(self):
        pass

    @staticmethod
    def match_operator(text, i):

        binary_dict = {
            "+": binary.add,
            "-": binary.sub,
            "*": binary.mul,
            "/": binary.div,
            "^": binary.pow,
            "%": binary.mod,
            "$": binary.max,
            "&": binary.min,
            "@": binary.avg}

        right_oonary_dict = {"!": right_unary.factorial(text[i - 1])}

        left_oonary_dict = {"~": left_unary.tilda(text[i - 1])}

        if text[i] in binary_dict:
            func = binary_dict[text[i]]
            return func(text[i - 1], text[i + 1])
        elif text[i] in right_oonary_dict:
            func = right_oonary_dict[text[i]]
            return func(text[i - 1])
        elif text[i] in left_oonary_dict:
            func = left_oonary_dict[text[i]]
            return func(text[i + 1])
        return 0




