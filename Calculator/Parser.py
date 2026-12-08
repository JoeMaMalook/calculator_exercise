from email._header_value_parser import TokenList

from Lexer import Lexer


class Parser:
    def __init__(self,text):
        self.text = text.strip()


    @staticmethod
    def parse(self, text):
        pass

    def lexer(self):
        lexer = Lexer(self.text)
        Token_list = lexer.tokenize()
        return Token_list

    def operators(self):
        token_list = self.lexer()
        for i in token_list:
            if token_list[i] == "+" and token_list[i-1] == "0" and token_list[i+1] == "0":





if __name__ == '__main__':
    Parser = Parser('8*4+2')
    a = Parser.lexer()
    print(a)