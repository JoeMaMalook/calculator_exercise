from binary_operators import Operator as binary
from right_unary_operators import RightUnaryOperators as right_unary
from left_unary_operators import LeftUnaryOperators as left_unary
from minus_variations import MinusVariations
from exceptions import InvalidExpressionException


class calculator:
    def __init__(self, text: list[str], token_list: list[int]):
        self.text = text
        self.token_list = token_list

    @staticmethod
    def match_operator(operator, result):
        #matches the operator and calls it. returns either a function or a custom error
        binary_dict = binary.return_binary_dict()
        right_unary_dict = right_unary.return_right_unary_dict()
        left_unary_dict = left_unary.return_left_unary_dict()
        minus_variations_dict = MinusVariations.return_minus_variations_dict()

        if operator in left_unary_dict:
            if len(result) < 1:
                raise (InvalidExpressionException
                       (f"Missing operand for left unary operator:"
                        f" {operator}"))
            op1 = result.pop()
            return left_unary_dict[operator](op1)

        elif operator in right_unary_dict:
            if len(result) < 1:
                raise (InvalidExpressionException
                       (f"Missing operand for right unary operator:"
                        f" {operator}"))
            op1 = result.pop()
            return right_unary_dict[operator](op1)

        elif operator in minus_variations_dict:
            if len(result) < 1:
                raise (InvalidExpressionException
                       (f"Missing operand for minus variation operator: "
                        f"{operator}"))
            op1 = result.pop()
            return minus_variations_dict[operator](op1)

        elif operator in binary_dict:
            if len(result) < 2:
                raise (InvalidExpressionException
                       (f"Missing operands for binary operator: {operator}"))
            op2 = result.pop()
            op1 = result.pop()
            return binary_dict[operator](op1, op2)

        raise (InvalidExpressionException
               (f"Unknown operator: {operator}"))

    def calculate(self):
        #calculates an expression from a list using post-fix calculation
        result = []
        i = 0
        while i < len(self.text):
            if self.token_list[i] == 0:
                result.append(float(self.text[i]))
            elif self.token_list[i] > 0:
                calc_value = self.match_operator(self.text[i], result)
                if isinstance(calc_value, float) and calc_value.is_integer():
                    calc_value = int(calc_value)
                result.append(calc_value)
            i += 1

        if not result:
            raise InvalidExpressionException("Empty expression result")
        return result.pop()
