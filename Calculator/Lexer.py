class Lexer:
    def __init__(self, text, operator_dict):
        self.text = text
        self.operator_dict = operator_dict

    def tokenize(self) -> list[int]:
        #gives an identical list in size but each slot is his priority
        token_list = []
        for i in self.text:
            if i in self.operator_dict.keys():
                token_list.append(self.operator_dict[i])
            else:
                token_list.append(0)

        return token_list
