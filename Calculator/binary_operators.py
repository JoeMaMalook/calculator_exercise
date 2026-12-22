import const_operators as const
from exceptions import MathErrorException


class Operator:
    @staticmethod
    def add(op1, op2):
        return op1 + op2

    @staticmethod
    def sub(op1, op2):
        return op1 - op2

    @staticmethod
    def mul(op1, op2):
        return op1 * op2

    @staticmethod
    def div(op1, op2):
        return op1 / op2

    @staticmethod
    def mod(op1, op2):
        return op1 % op2

    @staticmethod
    def pow(op1, op2):
        if op1 < 0 and op2 % 1 != 0:
            raise MathErrorException(
                "Cannot raise a negative number to a fractional power"
            )
        return op1 ** op2

    @staticmethod
    def max(op1, op2):
        if op1 > op2:
            return op1
        elif op1 < op2:
            return op2
        else:
            return op1

    @staticmethod
    def min(op1, op2):
        if op1 < op2:
            return op1
        elif op1 > op2:
            return op2
        else:
            return op1

    @staticmethod
    def avg(op1, op2):
        return (op1 + op2) / 2.0

    @staticmethod
    def return_binary_dict():
        binary_dict = {const.PLUS: Operator.add,
                       const.MINUS: Operator.sub,
                       const.MUL: Operator.mul,
                       const.DIV: Operator.div,
                       const.MOD: Operator.mod,
                       const.POW: Operator.pow,
                       const.MAX: Operator.max,
                       const.MIN: Operator.min,
                       const.AVG: Operator.avg, }
        return binary_dict
