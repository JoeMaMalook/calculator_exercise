
class RightUnaryOperators:
    @staticmethod
    def factorial(op1):
        sum = 0
        op1 = int(op1)
        if op1 <0:
            raise ValueError("factorial is not defined to negative numbers")
        for i in range(1, op1 + 1):
            sum += i
        return sum

