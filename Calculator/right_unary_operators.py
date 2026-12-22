import const_operators as const


class RightUnaryOperators:
    @staticmethod
    def factorial(op1):
        #returns the factorial of op1
        if op1 < 0 or op1 % 1 != 0:
            raise ValueError(
                "factorial is not defined for negative or non-integer numbers"
            )
        op1 = int(op1)
        if op1 == 0:
            return 1
        total = 1
        i = 2
        while i <= op1:
            total *= i
            i += 1

        return total

    @staticmethod
    def hashtag(op1):
        #returns the sum of all the individual numbers in a number
        original = float(op1)
        op1 = list(str(op1))
        result = 0.0
        if original < 0:
            op1[0] = 0
            for i in op1:
                if i == const.DOT:
                    continue
                else:
                    result += float(i)
            if result.is_integer():
                result = int(result)
            return result * (-1)
        else:
            for i in op1:
                if i == const.DOT:
                    continue
                else:
                    result += float(i)
            if result.is_integer():
                result = int(result)
            return result

    @staticmethod
    def return_right_unary_dict():
        #returns a dictionary of all right unary operators
        right_unary_dict = {const.FACTORIAL: RightUnaryOperators.factorial,
                            const.HASHTAG: RightUnaryOperators.hashtag}
        return right_unary_dict
