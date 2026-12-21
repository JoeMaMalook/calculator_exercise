from const_operators import *

class LeftUnaryOperators:
    @staticmethod
    def tilda(op1):
        op1 = int(op1)
        return op1 * (-1)

    @staticmethod
    def return_left_unary_dict():
        return {
            TILDA: LeftUnaryOperators.tilda,
        }