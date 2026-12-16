from Operations import Operator
from Lexer import Lexer

class Parser:
    def __init__(self,text, token_list):
        self.text = text
        self.token_list = token_list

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

    @staticmethod
    def to_list(text:list[str]) -> list[str]:
        Text = []
        for char in text:
            Text.append(char)
        return Text

    @staticmethod
    def unite_numbers(text:list[str], operator_dict):
        first = None
        last = first
        count = 10
        sum = 0
        text = Parser.to_list(text)
        dotflag = False

        for i in range(len(text)):
            if dotflag == False:
                if text[i] not in operator_dict:
                    if first == None:
                        first = i

                    if text[i] == '.':
                        dotflag = True
                        continue

                    sum *= 10
                    sum += int(text[i])

                    if i + 1 == len(text):
                        last = len(text)
                        break

                    elif text[i + 1] in operator_dict:
                        last = i + 1
                        break

            if dotflag == True:
                if text[i] not in operator_dict:
                    sum += int(text[i]) / count
                    count *= 10
                elif text[i] in operator_dict:
                    last = i
                    break

        if first is not None:
            if last is None:
                last = len(text)
            temp = text[last:]
            text = text[:first]
            sum = str(sum)
            text.append(sum)
            text.extend(temp)
            return text
        else:
            return text


    @staticmethod
    def infix_to_postfix(text: list[str], operator_dict: dict[str, int]) -> list[str]:
        postfix = []
        stack = []

        left_unary = {'~'}
        right_unary = {'!'}
        right_associative = {'^'} | left_unary

        for token in text:
            if token.isalnum():
                postfix.append(token)
            elif token == '(':
                stack.append(token)
            elif token == ')':
                while stack and stack[-1] != '(':
                    postfix.append(stack.pop())
                if stack and stack[-1] == '(':
                    stack.pop()
            elif token in right_unary:
                while (
                        stack
                        and stack[-1] != '('
                        and operator_dict[token] < operator_dict[stack[-1]]
                ):
                    postfix.append(stack.pop())
                postfix.append(token)
            elif token in operator_dict:
                while (
                        stack
                        and stack[-1] != '('
                        and (
                                operator_dict[token] < operator_dict[stack[-1]]
                                or (
                                        operator_dict[token] == operator_dict[stack[-1]]
                                        and token not in right_associative
                                )
                        )
                ):
                    postfix.append(stack.pop())
                stack.append(token)

        while stack:
            postfix.append(stack.pop())

        return postfix


if __name__ == '__main__':
    Parser = Parser('8*4+2--4',[0,2,0,1,0])
    num = Parser.unite_numbers(Parser.text, Parser.operator_dict)
    print(Parser.infix_to_postfix(num, Parser.operator_dict))

