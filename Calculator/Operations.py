class Operator:
    @staticmethod
    def add(a , b):
        return a + b

    @staticmethod
    def sub(a , b):
        return a - b

    @staticmethod
    def mul(a , b):
        return a * b

    @staticmethod
    def div(a , b):
        return a / b

    @staticmethod
    def mod(a , b):
        return a % b

    @staticmethod
    def pow(a , b):
        return a ** b

    @staticmethod
    def max(a , b):
        if a > b:
            return a
        elif a < b:
            return b
        else:
            return a

    @staticmethod
    def min(a , b):
        if a < b:
            return a
        elif a > b:
            return b
        else:
            return a

    @staticmethod
    def avg(a , b):
        return (a + b) / 2.0

