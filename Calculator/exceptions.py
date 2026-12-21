
class InvalidExpression(Exception):
    def __init__(self, message : str = ''):
        self.__message = f"InvalidExpression{message}"
        super().__init__(self.__message)

    def get_message(self) -> str:
        return self.__message


class StopCalculatorException(KeyboardInterrupt):
    def __init__(self, message : str = ''):
        self.__message = f"StopCalculatorException{message}"

class MathErrorException(InvalidExpression):
    def __init__(self, message : str = ''):
        self.__message = f"MathErrorException{message}"



