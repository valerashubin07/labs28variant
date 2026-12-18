from dataclasses import dataclass

KEYWORDS = {
    "если", "иначе", "пока", "возврат",
    "функция", "истина", "ложь", "программа", "конец"
}

SINGLE = set("+-*/%=<>!(){}[],;.:")
DOUBLE = {"==", "!=", "<=", ">=", "+=", "-=", "&&", "||", "++", "->"}

class LexError(Exception):
    def __init__(self, message: str, line: int, col: int):
        super().__init__(f"Лексическая ошибка [строка {line}, столбец {col}]: {message}")
        self.line = line
        self.col = col

@dataclass
class Token:
    type: str
    value: str
    line: int
    col: int

    def __repr__(self) -> str:
        return f"{self.type:<6} | {self.value!r:<15} | {self.line}:{self.col}"
