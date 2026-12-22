import const_operators as const
from binary_operators import Operator
from exceptions import InvalidExpressionException, MathErrorException
from right_unary_operators import RightUnaryOperators
from left_unary_operators import LeftUnaryOperators


class Validation:
    def __init__(self, text, operator_dict):
        self.text = text
        self.operator_dict = operator_dict

    @staticmethod
    def _check_empty(text: str) -> bool:
        #checks if the input is empty
        # and raises an exception if needed
        if text == "":
            raise InvalidExpressionException("Empty text")
        else:
            return True

    @staticmethod
    def _check_spaces_and_tabs(text: str) -> bool:
        #checks the input for tabs and spaces
        # and raises an exception if needed
        for char in text:
            if char in '\t':
                raise InvalidExpressionException(
                    "Spaces and tabs are not allowed"
                )
        return True

    @staticmethod
    def _check_multiple_dots(text: str) -> bool:
        #checks for illegal placement of decimal points
        # and raises an exception if needed
        has_dot = False
        i = 0
        while i < len(text):
            char = text[i]
            if char == const.DOT:
                if has_dot:
                    raise InvalidExpressionException(
                        "A number cannot have multiple decimal dots"
                    )
                has_dot = True
                prev_char = text[i - 1] if i > 0 else None
                next_char = text[i + 1] if i + 1 < len(text) else None
                if (prev_char is None or prev_char not in "0123456789") and (
                        next_char is None or next_char not in "0123456789"
                ):
                    raise InvalidExpressionException(
                        "only decimal point is invalid"
                    )
            elif char not in "0123456789":
                has_dot = False
            i += 1
        return True

    @staticmethod
    def _char_valid(text: str, operator_dict) -> bool:
        #checks if all the chars in the input are legal
        for char in text:
            if not (
                char in operator_dict
                or char in "0123456789."
            ):
                raise InvalidExpressionException(
                    f"Invalid character: '{char}'"
                )
        return True

    @staticmethod
    def _check_parenthesis(text: str, operator_dict) -> bool:
        #check for illegal use of parenthesis such as
        #closed parenthesis without a pair or vise versa
        #and an empty expression inside a parenthesis
        count = 0
        i = 0
        while i < len(text):
            prev_char = text[i - 1] if i > 0 else None
            next_char = text[i + 1] if i + 1 < len(text) else None
            if text[i] == const.OPEN_PAREN:
                count += 1
                if prev_char is not None and (
                    prev_char in "0123456789."
                    or prev_char == const.CLOSE_PAREN
                ):
                    raise MathErrorException(
                        "cannot have an opening parenthesis "
                        "without an operator before"
                    )
            elif text[i] == const.CLOSE_PAREN:
                if next_char is not None and (
                    next_char in "0123456789."
                    or next_char == const.OPEN_PAREN
                ):
                    raise MathErrorException(
                        "cannot have a closing parenthesis "
                        "without an operator before"
                    )
                if count == 0:
                    raise InvalidExpressionException(
                        "Unmatched closing parenthesis ')'"
                    )
                if prev_char == const.OPEN_PAREN:
                    raise MathErrorException(
                        "cannot have an empty parenthesis"
                    )
                count -= 1
            i += 1
        if count != 0:
            raise InvalidExpressionException(
                "Unclosed opening parenthesis '('"
            )
        return True

    @staticmethod
    def _check_multiple_tilda(text: str, operator_dict) -> bool:
        #checks for multiple tildas in a row
        count = 0
        for char in text:
            if char == const.TILDA:
                count += 1
                if count > 1:
                    raise InvalidExpressionException(
                        "Multiple tildas in a row are invalid"
                    )
            else:
                count = 0
        return True

    @staticmethod
    def _check_tilda_placement(text: str) -> bool:
        #checks for tilda placement after a unary minus
        flag = False
        i = 0

        while i < len(text):
            if text[i] == const.MINUS and (
                i == 0 or text[i - 1] == const.OPEN_PAREN or flag
            ):
                flag = True
            elif text[i] == const.TILDA and flag:
                raise InvalidExpressionException(
                    "Tilda cannot come after an unary minus"
                )
            else:
                flag = False
            i += 1
        return True

    @staticmethod
    def _before_binary(text: str) -> bool:
        #checks if whats before an binary operator is legal
        binary_ops = Operator.return_binary_dict()
        right_unary = RightUnaryOperators.return_right_unary_dict()
        i = 0
        while i < len(text):
            char = text[i]
            if char in binary_ops and char != const.MINUS:
                prev_char = text[i - 1] if i > 0 else None
                if prev_char is None or not (
                        prev_char in "0123456789."
                        or prev_char == const.CLOSE_PAREN
                        or prev_char in right_unary
                ):
                    raise InvalidExpressionException(
                        f"'{prev_char}' before binary operator "
                        f"'{char}' is invalid"
                    )
            i += 1
        return True

    @staticmethod
    def _after_binary(text: str) -> bool:
        # checks if whats after an binary operator is legal
        binary_ops = Operator.return_binary_dict()
        left_unary = LeftUnaryOperators.return_left_unary_dict()
        i = 0
        while i < len(text):
            char = text[i]
            if char in binary_ops:
                next_char = text[i + 1] if i + 1 < len(text) else None
                if next_char is None or not (
                        next_char in "0123456789."
                        or next_char == const.OPEN_PAREN
                        or next_char in left_unary
                        or next_char == const.MINUS
                ):
                    raise InvalidExpressionException(
                        f"'{next_char}' after binary operator "
                        f"'{char}' is invalid"
                    )
            i += 1
        return True

    @staticmethod
    def _binary_operators(text: str) -> bool:
        #checks if both before binary and after binary are true
        for char in text:
            if (
                Validation._before_binary(text)
                and Validation._after_binary(text)
            ):
                return True
        return False

    @staticmethod
    def _check_right_unary(text: str) -> bool:
        #checks if whats before and after
        # a right unary operator is legal
        i = 0
        while i < len(text):
            char = text[i]
            if char in RightUnaryOperators.return_right_unary_dict():
                prev_char = text[i - 1] if i > 0 else None
                next_char = text[i + 1] if i + 1 < len(text) else None
                if (
                        prev_char is None
                        or prev_char == const.OPEN_PAREN
                        or prev_char in Operator.return_binary_dict()
                        or prev_char in (
                            LeftUnaryOperators.return_left_unary_dict()
                        )
                ):
                    raise InvalidExpressionException(
                        f"'{prev_char}' before right unary operator "
                        f"'{char}' is invalid"
                    )

                if next_char is not None and (
                        next_char in "0123456789."
                        or next_char == const.OPEN_PAREN
                        or next_char in (
                            LeftUnaryOperators.return_left_unary_dict()
                        )
                ):
                    raise InvalidExpressionException(
                        f"'{next_char}' after right unary operator "
                        f"'{char}' is invalid"
                    )

            i += 1

        return True

    @staticmethod
    def _check_left_unary(text: str) -> bool:
        #checks if whats before and after
        # a left unary operator is legal
        i = 0
        while i < len(text):
            char = text[i]
            if char in LeftUnaryOperators.return_left_unary_dict():
                prev_char = text[i - 1] if i > 0 else None
                next_char = text[i + 1] if i + 1 < len(text) else None
                if prev_char is not None and (
                        prev_char in "0123456789."
                        or prev_char == const.CLOSE_PAREN
                        or prev_char in (
                            RightUnaryOperators.return_right_unary_dict()
                        )
                ):
                    raise InvalidExpressionException(
                        f"'{prev_char}' before left unary operator "
                        f"'{char}' is invalid"
                    )
                if (
                        next_char is None
                        or next_char == const.CLOSE_PAREN
                        or next_char in (
                            RightUnaryOperators.return_right_unary_dict()
                        )
                        or (
                            next_char in Operator.return_binary_dict()
                            and next_char != const.MINUS
                        )
                ):
                    raise InvalidExpressionException(
                        f"'{next_char}' after left unary operator "
                        f"'{char}' is invalid"
                    )
            i += 1

        return True

    def Validate(self) -> bool:
        #checks if all the validation process is ok
        #and there are no errors
        return (
                self._check_empty(self.text)
                and self._check_spaces_and_tabs(self.text)
                and self._char_valid(self.text, self.operator_dict)
                and self._check_multiple_dots(self.text)
                and self._check_parenthesis(self.text, self.operator_dict)
                and self._check_multiple_tilda(self.text, self.operator_dict)
                and self._check_tilda_placement(self.text,)
                and self._binary_operators(self.text)
                and self._check_right_unary(self.text)
                and self._check_left_unary(self.text)
        )
