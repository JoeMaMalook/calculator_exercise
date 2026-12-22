import const_operators as const


class LeftUnaryOperators:
    @staticmethod
    def tilda(op1):
        #returns the opposite number of op1
        op1 = float(op1)
        if op1.is_integer():
            return int(op1) * (-1)
        return op1 * (-1)

    @staticmethod
    def return_left_unary_dict():
        #returns a dictionary of all left unary operators and their functions
        return {
            const.TILDA: LeftUnaryOperators.tilda,
        }
