from const_operators import *


class MinusVariations:
    @staticmethod
    def calc_unary_minus(op1):
        return -op1

    @staticmethod
    def calc_sign_minus(op1):
        return -op1

    @staticmethod
    def unary_minus():
        return UNARY_MINUS

    @staticmethod
    def sign_minus():
        return SIGN_MINUS

    @staticmethod
    def return_minus_variations_dict():
        return {
            UNARY_MINUS: MinusVariations.calc_unary_minus,
            SIGN_MINUS: MinusVariations.calc_sign_minus,
        }