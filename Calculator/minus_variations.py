import const_operators as const


class MinusVariations:
    @staticmethod
    def calc_unary_minus(op1):
        return -op1

    @staticmethod
    def calc_sign_minus(op1):
        return -op1

    @staticmethod
    def unary_minus():
        return const.UNARY_MINUS

    @staticmethod
    def sign_minus():
        return const.SIGN_MINUS

    @staticmethod
    def return_minus_variations_dict():
        return {
            const.UNARY_MINUS: MinusVariations.calc_unary_minus,
            const.SIGN_MINUS: MinusVariations.calc_sign_minus,
        }
