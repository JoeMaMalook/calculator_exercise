from Operations import Operator
from minuspipeline import MinusPipeline

class Parser:
    def __init__(self,text, operator_dict):
        self.text = text
        self.operator_dict = operator_dict


    @staticmethod
    def to_list(text:list[str]) -> list[str]:
        Text = []
        for char in text:
            Text.append(char)
        return Text


    @staticmethod
    def unite_numbers(text:list[str], operator_dict:dict[str, int]) -> list[str]:
        text = Parser.to_list(text)
        i = 0
        while(i < len(text)):
            if text[i] in operator_dict:
                i += 1
                continue

            dotflag = False
            first = None
            last = first
            count = 10
            sum = 0

            for j in range(i, len(text)):
                if dotflag == False:
                    if text[j] not in operator_dict:
                        if first == None:
                            first = j

                        if text[j] == '.':
                            dotflag = True
                            continue

                        sum *= 10
                        sum += int(text[j])

                        if j + 1 == len(text):
                            last = len(text)
                            break

                        elif text[j + 1] in operator_dict:
                            last = j + 1
                            break

                if dotflag == True:
                    if text[j] not in operator_dict:
                        sum += int(text[j]) / count
                        count *= 10
                    elif text[j] in operator_dict:
                        last = j
                        break

            if first is not None:
                if last is None:
                    last = len(text)
                temp = text[last:]
                text = text[:first]
                sum = str(sum)
                text.append(sum)
                text.extend(temp)
                i = first+1
            else:
                i += 1
        return text


    def infix_to_postfix(self) -> list[str]:
        #based on shaunting yard algorithm
        operator_dict = self.operator_dict

        postfix = []
        stack = []
        text = Parser.to_list(self.text)
        text = Parser.unite_numbers(text, operator_dict)
        text = MinusPipeline.run_all(text, operator_dict)

        left_unary = {'~'}
        right_unary = {'!'}
        right_associative = left_unary

        for token in text:
            if token not in operator_dict:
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


