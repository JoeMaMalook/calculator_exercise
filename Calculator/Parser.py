from Lexer import Lexer
from Operations import Operator

class Parser:
    def __init__(self,text):
        self.text = text.strip()



    def lexer(self):
        lexer = Lexer(self.text)
        Token_list = lexer.tokenize()
        return Token_list

    def Regular(self,token_list, i):
        if token_list[i] >0 and token_list[i-1] == 0 and token_list[i+1] == 0:
            return True
        else:
            return False

    @staticmethod
    def parse(self,text):
        token_list = self.lexer()
        operator = self.Operator()
        regular = self.Regular()
        count = 0
        max = 0

        for i in token_list:
            if i == 8:
                count += 1
                max = i

            elif i>=8 and count > 0:
                count += 1
                token_list[i] += count
                max = i









if __name__ == '__main__':
    Parser = Parser('8*4+2')
    a = Parser.lexer()
    print(a)