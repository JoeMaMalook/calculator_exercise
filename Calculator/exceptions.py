class InvalidExpressionException(Exception):
    #general exception if invalid expression is given
    def __init__(self, message: str = ""):
        self.__message = f"InvalidExpressionException: {message}"
        super().__init__(self.__message)

    def get_message(self):
        return self.__message


class StopCalculatorException(Exception):
    #an exception if the user stops the calculator
    def __init__(self, message: str = ''):
        super().__init__(f"StopCalculatorException: {message}")


class MathErrorException(InvalidExpressionException):
    #an exception if a math error occured
    def __init__(self, message: str = ''):
        super().__init__(f"MathErrorException: {message}")
