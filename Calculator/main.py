from Lexer import Lexer
from Parser import Parser
from calculator import calculator
from const_operators import Operator_Dict
from exceptions import (
    StopCalculatorException,
    InvalidExpressionException,
    MathErrorException,
)
from validation import Validation as valid


class Main:
    def __init__(self, text):
        self.text = "".join(text.split())

    operator_dict = Operator_Dict

    def Validate(self) -> bool:
        #validates text input
        validation = valid(self.text, self.operator_dict)
        validated = validation.Validate()
        return validated

    def Lexer(self) -> list[int]:
        #gets token list
        lexer = Lexer(self.text, self.operator_dict)
        token_list = lexer.tokenize()
        return token_list

    def Parser(self) -> list[str]:
        #parsing the expression to post-fix
        parse = Parser(self.text, self.operator_dict)
        self.text = parse.infix_to_postfix()
        return self.text

    def run_calculator(self):
        #calculates the expression
        self.Validate()
        self.Parser()
        token_list = self.Lexer()
        calc = calculator(self.text, token_list)
        return calc.calculate()

    @staticmethod
    def kelet():
        #gets an input from user
        kelet = str(input("tagil:"))
        return kelet


if __name__ == "__main__":
    while True:
        try:
            targil = input("tagil: ")
            result = Main(targil).run_calculator()
            print(f"solution: {result}")
        except KeyboardInterrupt:
            print(f"\n{StopCalculatorException("USER EXITED CALCULATOR")}")
            break

        except ZeroDivisionError:
            print("cannot divide by zero")

        except (InvalidExpressionException, MathErrorException) as err:
            print(err.get_message())
