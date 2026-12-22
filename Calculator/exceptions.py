
class InvalidExpressionException(Exception):
    def __init__(self, message: str = ""):
        self.__message = f"InvalidExpressionException: {message}"
        super().__init__(self.__message)

    def get_message(self):
        return self.__message

class StopCalculatorException(Exception):
    def __init__(self, message: str = ''):
        super().__init__(f"StopCalculatorException: {message}")


class MathErrorException(InvalidExpressionException):
    def __init__(self, message: str = ''):
        super().__init__(f"MathErrorException: {message}")
