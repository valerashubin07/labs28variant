import time
from ast_nodes import Number, Variable, BinOp, Assign, Print, If, While, HaltStmt
from compiler import Compiler
from vm import run
from disasm import disasm

def eval_ast(stmts, env=None):
    if env is None:
        env = {}
    def ev(node):
        match node:
            case Number(v): return v
            case Variable(n): return env[n]
            case BinOp("+", l, r): return ev(l) + ev(r)
            case BinOp("-", l, r): return ev(l) - ev(r)
            case BinOp("*", l, r): return ev(l) * ev(r)
            case BinOp("/", l, r): return ev(l) / ev(r)
            case BinOp("<", l, r): return int(ev(l) < ev(r))
            case BinOp("==", l, r): return int(ev(l) == ev(r))
    for st in stmts:
        match st:
            case Assign(n, e): env[n] = ev(e)
            case Print(e): pass
            case HaltStmt(): return
            case If(c, t, el):
                eval_ast(t if ev(c) else el, env)
            case While(c, b):
                while ev(c):
                    eval_ast(b, env)

def benchmark():
    prog = [
        Assign("s", Number(0)),
        Assign("i", Number(1)),
        While(
            BinOp("<", Variable("i"), Number(2001)),
            [
                Assign("s", BinOp("+", Variable("s"), Variable("i"))),
                Assign("i", BinOp("+", Variable("i"), Number(1))),
            ]
        ),
        Print(Variable("s"))
    ]
    comp = Compiler()
    for st in prog:
        comp.compile_stmt(st)
    comp.emit("HALT")

    def cpython_native():
        s, i = 0, 1
        while i < 2001:
            s += i
            i += 1
        return s

    times_cp, times_ast, times_vm = [], [], []
    for _ in range(5):
        t0 = time.perf_counter()
        cpython_native()
        times_cp.append(time.perf_counter() - t0)

        t0 = time.perf_counter()
        eval_ast(prog)
        times_ast.append(time.perf_counter() - t0)

        t0 = time.perf_counter()
        run(comp, silent=True)
        times_vm.append(time.perf_counter() - t0)

    print("=== Сравнение производительности (среднее из 5 запусков) ===")
    print(f"1. CPython напрямую:      {(sum(times_cp)/5)*1000:.4f} мс")
    print(f"2. Интерпретация AST:     {(sum(times_ast)/5)*1000:.4f} мс")
    print(f"3. Стековая ВМ (байткод): {(sum(times_vm)/5)*1000:.4f} мс")

if __name__ == "__main__":
    print("=== 1. Эталонный листинг: x = 3; print(x * x + 1) ===")
    ast_sample = [
        Assign("x", Number(3)),
        Print(BinOp("+", BinOp("*", Variable("x"), Variable("x")), Number(1)))
    ]
    c1 = Compiler()
    for st in ast_sample:
        c1.compile_stmt(st)
    c1.emit("HALT")
    print(disasm(c1))
    print("Результат исполнения:", end=" ")
    run(c1)

    print("\n=== 2. Вариант 28: Устранение мёртвого кода (DCE) ===")
    dead_prog = [
        Assign("a", Number(10)),
        Print(Variable("a")),
        HaltStmt(),
        Assign("dead_var", Number(999)),
        Print(Variable("dead_var")),
    ]
    c2 = Compiler(eliminate_dead_code=False)
    for st in dead_prog:
        c2.compile_stmt(st)
    c2.emit("HALT")
    print(f"Инструкций ДО оптимизации DCE:    {len(c2.code)}")
    removed = c2.optimize_dce()
    print(f"Удалено недостижимых инструкций:  {removed}")
    print(f"Инструкций ПОСЛЕ оптимизации DCE: {len(c2.code)}")
    print(disasm(c2))
    print("Результат исполнения:", end=" ")
    run(c2)
    print()
    benchmark()
