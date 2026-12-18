import sys
from lexer import Lexer
from tokens import LexError

def main():
    if len(sys.argv) < 2:
        print("Использование: python3 main.py <путь_к_файлу.src>")
        sys.exit(1)

    with open(sys.argv[1], "r", encoding="utf-8") as f:
        source = f.read()

    lexer = Lexer(source)
    try:
        tokens = lexer.tokenize()
        print(f"{'ТИП':<6} | {'ЗНАЧЕНИЕ':<15} | ПОЗИЦИЯ")
        print("-" * 36)
        for tok in tokens:
            print(tok)
    except LexError as err:
        print(err)
        sys.exit(2)

if __name__ == "__main__":
    main()
