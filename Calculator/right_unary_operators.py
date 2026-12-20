
class RightUnaryOperators:
    @staticmethod
    def factorial(op1):
        sum = 0
        op1 = int(op1)
        for i in range(1, op1 + 1):
            sum += i
        return sum

