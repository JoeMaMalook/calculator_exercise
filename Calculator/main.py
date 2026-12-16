from text_cleaner import Cleaner
from Lexer import Lexer
from Parser import Parser


class Main:
    def __init__(self,text):
        self.text = text

    def Lexer(self, text):
        token_list = Lexer(text)
        print(token_list)
        return token_list


    def Parser(self, text, token_list):
        text = Parser(text, token_list)



if __name__ == 'main':
    Text = Main('85+4()')
    print(Text.Lexer())
