import const_operators as const
from exceptions import MathErrorException


class Operator:
    @staticmethod
    def add(op1, op2):
        #returns sum of op1 and op2
        return op1 + op2

    @staticmethod
    def sub(op1, op2):
        # returns answer after op1 minus op2
        return op1 - op2

    @staticmethod
    def mul(op1, op2):
        # returns sum of op1 multiplied by op2
        return op1 * op2

    @staticmethod
    def div(op1, op2):
        # returns answer of op1 divided by op2

        return op1 / op2

    @staticmethod
    def mod(op1, op2):
        # returns answer of the leftover after op1 divided by op2
        return op1 % op2

    @staticmethod
    def pow(op1, op2):
        # returns answer of op1 to the power of op2
        if op1 < 0 and op2 % 1 != 0:
            raise MathErrorException(
                "Cannot raise a negative number to a fractional power"
            )
        return op1 ** op2

    @staticmethod
    def max(op1, op2):
        # returns the larger number
        if op1 > op2:
            return op1
        elif op1 < op2:
            return op2
        else:
            return op1

    @staticmethod
    def min(op1, op2):
        # returns the smaller number
        if op1 < op2:
            return op1
        elif op1 > op2:
            return op2
        else:
            return op1

    @staticmethod
    def avg(op1, op2):
        # returns the average of both numbers
        return (op1 + op2) / 2.0

    @staticmethod
    def return_binary_dict():
        # returns a dictionary of all the binary operators and their function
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
