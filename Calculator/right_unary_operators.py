
class RightUnaryOperators:
    def __init__(self ,op1):
        self.op1 = op1

    def factorial(self, op1):
        sum = 0
        for i in range(1, op1 + 1):
            sum += i
        return sum