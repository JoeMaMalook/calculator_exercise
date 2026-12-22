from const_operators import *
from minus_variations import MinusVariations
from right_unary_operators import RightUnaryOperators as right_unary
from binary_operators import Operator


class MinusPipeline:
    @staticmethod
    def determine_minus(text):
        operator_dict = Operator_Dict
        result = []
        i = 0
        while i < len(text):
            token = text[i]
            prev = result[i-1] if result else None
            if token == MINUS:
                if i == 0 or prev == OPEN_PAREN or prev == UNARY_MINUS:
                    result.append(MinusVariations.unary_minus())
                elif prev is not None and (prev not in operator_dict or
                                           prev == CLOSE_PAREN or
                                           prev in right_unary.return_right_unary_dict()):
                    result.append(MINUS)
                else:
                    result.append(MinusVariations.sign_minus())


            else:
                result.append(token)
            i += 1

        return result





