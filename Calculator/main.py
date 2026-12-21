from Lexer import Lexer
from Parser import Parser
from calculator import calculator
from const_operators import *



class Main:
    def __init__(self,text):
        self.text = text

    operator_dict = Operator_Dict

    def Lexer(self) -> list[int]:
        lexer = Lexer(self.text, self.operator_dict)
        token_list = lexer.tokenize()
        return token_list

    def Parser(self) -> list[str]:
        parse = Parser(self.text, self.operator_dict)
        self.text = parse.infix_to_postfix()
        return self.text

    def run_calculator(self):
        self.Parser()
        token_list = self.Lexer()
        calc = calculator(self.text, token_list)
        return calc.calculate()

    @staticmethod
    def kelet():
        kelet = str(input("tagil:"))
        return kelet

if __name__ == "__main__":
    while True:
        targil = Main.kelet()
        try:
            result = Main(targil).run_calculator()
            print(f"solution: {result}")
        except (ValueError, SyntaxError, ZeroDivisionError) as err:
            print(f"error: {err}")

        except KeyboardInterrupt as err:
            print(f"error: {err}")
            break
