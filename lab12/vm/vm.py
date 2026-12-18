from compiler import Compiler

def run(compiler: Compiler, silent: bool = False) -> list:
    stack: list = []
    variables: list = [None] * len(compiler.names)
    code = compiler.code
    ip = 0
    outputs = []

    while ip < len(code):
        instr = code[ip]
        ip += 1
        op, arg = instr.op, instr.arg

        match op:
            case "LOAD_CONST":
                stack.append(compiler.consts[arg])
            case "LOAD_VAR":
                val = variables[arg]
                if val is None:
                    raise RuntimeError(f"чтение неинициализированной переменной (индекс {arg})")
                stack.append(val)
            case "STORE_VAR":
                variables[arg] = stack.pop()
            case "UMINUS":
                stack.append(-stack.pop())
            case "ADD" | "SUB" | "MUL" | "DIV" | "EQ" | "LT":
                right = stack.pop()
                left = stack.pop()
                if op == "DIV" and right == 0:
                    raise ZeroDivisionError("деление на ноль в ВМ")
                res = {
                    "ADD": left + right,
                    "SUB": left - right,
                    "MUL": left * right,
                    "DIV": left / right,
                    "EQ": int(left == right),
                    "LT": int(left < right),
                }[op]
                stack.append(res)
            case "JUMP_IF_FALSE":
                if not stack.pop():
                    ip = arg
            case "JUMP_FWD" | "LOOP":
                ip = arg
            case "PRINT":
                val = stack.pop()
                outputs.append(val)
                if not silent:
                    print(val)
            case "HALT":
                break
            case _:
                raise RuntimeError(f"неизвестная инструкция: {op}")

    if stack:
        raise RuntimeError(f"нарушен инвариант стека: после HALT осталось {len(stack)} эл.")
    return outputs
