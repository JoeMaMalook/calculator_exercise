

class Lexer:
    def __init__(self, text):
        self.text = text
    operator_dict = {
        '+': 1,
        '-': 1.5,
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

    def tokenize(self):

        token_list = []
        for i in self.text:
            if i in self.operator_dict.keys():
                token_list.append(self.operator_dict[i])
            else:
                token_list.append(0)

        return token_list



if __name__ == '__main__':
    lexer = Lexer('8+2*4!()')
    a = lexer.tokenize()
    print(a)
