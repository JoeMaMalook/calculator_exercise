class MinusPipeline:
    @staticmethod
    def check_sub_minus(text: list[str], operator_dict: dict[str, int]) -> list[str]:
        result = []
        i = 0
        while i < len(text):
            char = text[i]
            if char == '-':
                prev = result[-1] if result else None
                prev_is_op = (
                    prev in operator_dict
                    and prev != ')'
                    and operator_dict[prev] <= 3
                )
                if not prev_is_op:
                    result.append(char)
                else:
                    result.append('~')
            else:
                result.append(char)
            i += 1
        return result

    @staticmethod
    def check_unary_minus(text: list[str], operator_dict: dict[str, int]) -> list[str]:
        result = []
        i = 0
        while i < len(text):
            char = text[i]
            if char == '-':
                prev = result[-1] if result else None
                prev_is_op = (
                    prev in operator_dict
                    and prev != ')'
                    and operator_dict[prev] <= 3
                )
                if prev is None or prev == '(' or prev == '~' or prev_is_op:
                    result.append('~')
                    if i + 3 < len(text) and text[i + 2] == '^':
                        result.extend(['(', text[i + 1], '^', text[i + 3], ')'])
                        i += 4
                        continue
                else:
                    result.append('-')
            else:
                result.append(char)
            i += 1
        return result

    @staticmethod
    def check_sign_minus(text: list[str], operator_dict: dict[str, int]) -> list[str]:
        result = []
        i = 0
        while i < len(text):
            char = text[i]
            if char == '-':
                prev = result[-1] if result else None
                prev_is_op = (
                    prev in operator_dict
                    and prev != ')'
                )
                if not prev_is_op:
                    result.append(char)
                else:
                    result.append('~')
            else:
                result.append(char)
            i += 1
        return result

    @classmethod
    def run_all(cls, text: list[str], operator_dict: dict[str, int]) -> list[str]:
        tokens = list(text)
        tokens = cls.check_sign_minus(tokens, operator_dict)
        tokens = cls.check_sub_minus(tokens, operator_dict)
        tokens = cls.check_unary_minus(tokens, operator_dict)
        return tokens