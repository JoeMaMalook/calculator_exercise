
class Lexer:
    def __init__(self, text):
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

    def tokenize(self):
        count = 0
        token_list = []
        for i in self.text:
            if i in self.operator_dict.keys():
                token_list.append(self.operator_dict[i])
            else:
                token_list.append(0)


        for i in range(len(token_list)):
            if token_list[i] == 7:
                count += 1
                token_list[i] = 10 + count

            elif token_list[i] == 8:
                count -= 1
                token_list[i] = 10 + count + 1

        return token_list


if __name__ == '__main__':
    lexer = Lexer(['12','+','3','/','7','(','(','(',')',')','(',')',')'])
    a = lexer.tokenize()
    print(a)
