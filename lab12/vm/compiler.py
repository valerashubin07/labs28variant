from dataclasses import dataclass
from ast_nodes import (
    Number, Variable, UnaryOp, BinOp, Assign, Print, If, While, HaltStmt
)

@dataclass
class Instruction:
    op: str
    arg: int | None = None

class Compiler:
    def __init__(self, eliminate_dead_code: bool = True) -> None:
        self.code: list[Instruction] = []
        self.consts: list[int | float] = []
        self.names: dict[str, int] = {}
        self.eliminate_dead_code = eliminate_dead_code

    def emit(self, op: str, arg: int | None = None) -> int:
        self.code.append(Instruction(op, arg))
        return len(self.code) - 1

    def const_index(self, value: int | float) -> int:
        if value not in self.consts:
            self.consts.append(value)
        return self.consts.index(value)

    def var_index(self, name: str) -> int:
        if name not in self.names:
            self.names[name] = len(self.names)
        return self.names[name]

    def compile_expr(self, node) -> None:
        match node:
            case Number(value):
                self.emit("LOAD_CONST", self.const_index(value))
            case Variable(name):
                self.emit("LOAD_VAR", self.var_index(name))
            case UnaryOp("-", operand):
                self.compile_expr(operand)
                self.emit("UMINUS")
            case BinOp(op, left, right):
                self.compile_expr(left)
                self.compile_expr(right)
                op_map = {
                    "+": "ADD", "-": "SUB", "*": "MUL", "/": "DIV",
                    "==": "EQ", "<": "LT"
                }
                self.emit(op_map[op])
            case _:
                raise TypeError(f"неизвестный узел выражения: {node!r}")

    def compile_block(self, stmts: list) -> None:
        for stmt in stmts:
            if self.eliminate_dead_code and self.code and self.code[-1].op in ("HALT", "JUMP_FWD", "LOOP"):
                break
            self.compile_stmt(stmt)

    def compile_stmt(self, node) -> None:
        match node:
            case Assign(name, expr):
                self.compile_expr(expr)
                self.emit("STORE_VAR", self.var_index(name))
            case Print(expr):
                self.compile_expr(expr)
                self.emit("PRINT")
            case HaltStmt():
                self.emit("HALT")
            case If(condition, then_body, else_body):
                self.compile_expr(condition)
                patch_then = self.emit("JUMP_IF_FALSE")
                self.compile_block(then_body)
                if else_body:
                    patch_end = self.emit("JUMP_FWD")
                    self.code[patch_then].arg = len(self.code)
                    self.compile_block(else_body)
                    self.code[patch_end].arg = len(self.code)
                else:
                    self.code[patch_then].arg = len(self.code)
            case While(condition, body):
                loop_start = len(self.code)
                self.compile_expr(condition)
                patch_exit = self.emit("JUMP_IF_FALSE")
                self.compile_block(body)
                self.emit("LOOP", loop_start)
                self.code[patch_exit].arg = len(self.code)
            case _:
                raise TypeError(f"неизвестный оператор: {node!r}")

    def optimize_dce(self) -> int:
        n = len(self.code)
        if n == 0:
            return 0

        targets = {0}
        for instr in self.code:
            if instr.op in ("JUMP_FWD", "JUMP_IF_FALSE", "LOOP") and instr.arg is not None:
                targets.add(instr.arg)

        reachable = [False] * n
        alive = True
        for i, instr in enumerate(self.code):
            if i in targets:
                alive = True
            if alive:
                reachable[i] = True
                if instr.op in ("JUMP_FWD", "LOOP", "HALT"):
                    alive = False

        remap = {}
        new_code = []
        for old_idx, instr in enumerate(self.code):
            if reachable[old_idx]:
                remap[old_idx] = len(new_code)
                new_code.append(instr)
        remap[n] = len(new_code)

        for instr in new_code:
            if instr.op in ("JUMP_FWD", "JUMP_IF_FALSE", "LOOP") and instr.arg is not None:
                instr.arg = remap[instr.arg]

        removed = n - len(new_code)
        self.code = new_code
        return removed
