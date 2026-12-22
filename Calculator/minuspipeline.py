import const_operators as const
from minus_variations import MinusVariations
from right_unary_operators import RightUnaryOperators as right_unary


class MinusPipeline:
    @staticmethod
    def determine_minus(text):
        #determines which minus is which
        # (sub minus,unary minus or sign minus) and marks it as needed
        operator_dict = const.Operator_Dict
        result = []
        i = 0
        while i < len(text):
            token = text[i]
            prev = result[i-1] if result else None
            if token == const.MINUS:
                if (
                    i == 0
                    or prev == const.OPEN_PAREN
                    or prev == const.UNARY_MINUS
                ):
                    result.append(MinusVariations.unary_minus())
                elif prev is not None and (
                    prev not in operator_dict
                    or prev == const.CLOSE_PAREN
                    or prev in right_unary.return_right_unary_dict()
                ):
                    result.append(const.MINUS)
                else:
                    result.append(MinusVariations.sign_minus())

            else:
                result.append(token)
            i += 1

        return result
