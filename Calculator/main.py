from Lexer import Lexer
from Parser import Parser
from calculator import calculator


class Main:
    def __init__(self,text):
        self.text = text

    operator_dict = {
        '+': 1,
        '-': 1,
        '*': 2,
        '/': 2,
        '^': 3,
        '%': 4,
        '$': 5,
        '&': 5,
        '@': 5,
        '~': 6,
        '!': 6,
        '(': 7,
        ')': 8,
    }

    def Parser(self) -> list[str]:
        parse = Parser(self.text, self.operator_dict)
        self.text = parse.infix_to_postfix()
        return self.text

    def Lexer(self) -> list[int]:
        lexer = Lexer(self.text, self.operator_dict)
        token_list = lexer.tokenize()
        return token_list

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
    targil = Main.kelet()
    try:
        result = Main(targil).run_calculator()
        print(f"solution: {result}")
    except (ValueError, SyntaxError, ZeroDivisionError) as err:
        print(f"error: {err}")
