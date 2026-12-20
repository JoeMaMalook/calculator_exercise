from Operations import Operator as binary
from right_unary_operators import RightUnaryOperators as right_unary
from left_unary_operators import LeftUnaryOperators as left_unary

class calculator:
    def __init__(self, text:list[str], token_list:list[int]):
        self.text = text
        self.token_list = token_list

    @staticmethod
    def match_operator(operator, result):
        binary_dict = {
            "+": binary.add,
            "-": binary.sub,
            "*": binary.mul,
            "/": binary.div,
            "^": binary.pow,
            "%": binary.mod,
            "$": binary.max,
            "&": binary.min,
            "@": binary.avg,
        }
        right_oonary_dict = {"!": right_unary.factorial}
        left_oonary_dict = {"~": left_unary.tilda}

        if operator in binary_dict:
            op2 = result.pop()
            op1 = result.pop()
            func = binary_dict[operator]
            return func(op1, op2)
        elif operator in right_oonary_dict:
            op1 = result.pop()
            func = right_oonary_dict[operator]
            return func(op1)
        elif operator in left_oonary_dict:
            op1 = result.pop()
            func = left_oonary_dict[operator]
            return func(op1)
        raise ValueError(f"Unknown operator: {operator}")

    def calculate(self):
        result = []

        for i in range(len(self.text)):
            if self.token_list[i] == 0:
                result.append(float(self.text[i]))
            elif self.token_list[i] > 0:
                calc_value = self.match_operator(self.text[i], result)
                if calc_value.is_integer() == True:
                    calc_value = int(calc_value)
                    result.append(calc_value)
                else:
                    result.append(calc_value)


        answer = result.pop()
        return answer
