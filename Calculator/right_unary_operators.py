from const_operators import *

class RightUnaryOperators:
    @staticmethod
    def factorial(op1):
        op1 = int(op1)
        if op1 < 0:
            raise ValueError("factorial is not defined for negative numbers")
        if op1 == 0:
            return 1
        total = 1
        i = 2
        while i <= op1:
            total *= i
            i += 1
        return total

    @staticmethod
    def return_right_unary_dict():
        right_unary_dict = {FACTORIAL: RightUnaryOperators.factorial}
        return right_unary_dict
