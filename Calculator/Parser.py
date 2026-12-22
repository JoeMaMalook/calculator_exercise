from minus_variations import MinusVariations
from minuspipeline import MinusPipeline
from right_unary_operators import RightUnaryOperators
from left_unary_operators import LeftUnaryOperators
import const_operators as const


class Parser:
    def __init__(self, text, operator_dict):
        self.text = text
        self.operator_dict = operator_dict

    @staticmethod
    def unite_numbers(text: list[str],
                      operator_dict: dict[str, int]) -> list[str]:
        #unites a number to a single cell instead of each char after another
        text = list(text)
        i = 0
        while (i < len(text)):
            if text[i] in operator_dict:
                i += 1
                continue

            dotflag = False
            first = None
            last = first
            count = 10
            sum = 0

            for j in range(i, len(text)):
                if dotflag is False:
                    if text[j] not in operator_dict:
                        if first is None:
                            first = j

                        if text[j] == const.DOT:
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

                if dotflag is True:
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
        # based on shaunting yard algorithm
        # parses the list from infix to post-fix
        operator_dict = self.operator_dict

        postfix = []
        stack = []
        text = Parser.unite_numbers(self.text, operator_dict)
        text = MinusPipeline.determine_minus(text)

        minus_variations = MinusVariations.return_minus_variations_dict()
        left_unary = LeftUnaryOperators.return_left_unary_dict()
        right_unary = RightUnaryOperators.return_right_unary_dict()
        right_associative = left_unary | minus_variations

        for token in text:
            if token not in operator_dict:
                postfix.append(token)
            elif token == const.OPEN_PAREN:
                stack.append(token)
            elif token == const.CLOSE_PAREN:
                while stack and stack[-1] != const.OPEN_PAREN:
                    postfix.append(stack.pop())
                if stack and stack[-1] == const.OPEN_PAREN:
                    stack.pop()
            elif token in right_unary:
                while (
                        stack
                        and stack[-1] != const.OPEN_PAREN
                        and operator_dict[token] <= operator_dict[stack[-1]]
                ):
                    postfix.append(stack.pop())
                postfix.append(token)
            elif token in operator_dict:
                while (
                        stack
                        and stack[-1] != const.OPEN_PAREN
                        and (
                                operator_dict[token] < operator_dict[stack[-1]]
                                or (
                                        operator_dict[token] ==
                                        operator_dict[stack[-1]]
                                        and token not in right_associative
                                )
                        )
                ):
                    postfix.append(stack.pop())
                stack.append(token)

        while stack:
            postfix.append(stack.pop())
        return postfix
