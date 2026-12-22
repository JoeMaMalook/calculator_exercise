from const_operators import *
from exceptions import MathErrorException

class Operator:
    @staticmethod
    def add(a , b):
        return a + b

    @staticmethod
    def sub(a , b):
        return a - b

    @staticmethod
    def mul(a , b):
        return a * b

    @staticmethod
    def div(a , b):
        return a / b

    @staticmethod
    def mod(a , b):
        return a % b

    @staticmethod
    def pow(a , b):
        if a < 0 and b % 1 != 0:
            raise MathErrorException("Cannot raise a negative number to a fractional power")
        return a ** b

    @staticmethod
    def max(a , b):
        if a > b:
            return a
        elif a < b:
            return b
        else:
            return a

    @staticmethod
    def min(a , b):
        if a < b:
            return a
        elif a > b:
            return b
        else:
            return a

    @staticmethod
    def avg(a , b):
        return (a + b) / 2.0


    @staticmethod
    def return_binary_dict():
        binary_dict = {PLUS: Operator.add,
                       MINUS: Operator.sub,
                       MUL: Operator.mul,
                       DIV: Operator.div,
                       MOD: Operator.mod,
                       POW: Operator.pow,
                       MAX: Operator.max,
                       MIN: Operator.min,
                       AVG: Operator.avg,}
        return binary_dict

