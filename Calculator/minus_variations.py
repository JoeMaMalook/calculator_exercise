import const_operators as const


class MinusVariations:
    @staticmethod
    def calc_unary_minus(op1):
        # returns the answer after unary minus
        return -op1

    @staticmethod
    def calc_sign_minus(op1):
        #returns the answer after sign minus
        return -op1

    @staticmethod
    def unary_minus():
        #returns a string to mark the minus is a unary minus
        return const.UNARY_MINUS

    @staticmethod
    def sign_minus():
        # returns a string to mark the minus is a sign minus
        return const.SIGN_MINUS

    @staticmethod
    def return_minus_variations_dict():
        #returns a fictionary of all special minus cases
        return {
            const.UNARY_MINUS: MinusVariations.calc_unary_minus,
            const.SIGN_MINUS: MinusVariations.calc_sign_minus,
        }
