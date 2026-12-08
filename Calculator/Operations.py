

class Operator:

    def __init__(self, a , b):
        self.a = float(a)
        self.b = float(b)

    def add(self ,a , b):
        return a + b

    def sub(self ,a , b):
        return a - b

    def mul(self ,a , b):
        return a * b

    def div(self ,a , b):
        return a / b

    def mod(self ,a , b):
        return a % b

    def pow(self ,a , b):
        return a ** b

    def max(self ,a , b):
        if a > b:
            return a
        elif a < b:
            return b
        else:
            return a

    def min(self ,a , b):
        if a < b:
            return a
        elif a > b:
            return b
        else:
            return a

    def avg(self ,a , b):
        return (a + b) / 2.0

    def tilda(self ,a):
        return (a * (-1))

    def factorial(self ,a):
        sum = 0
        for i in range(1,a+1):
            sum += i
        return sum
