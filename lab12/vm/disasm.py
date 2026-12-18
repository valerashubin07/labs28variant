from compiler import Compiler

def disasm(compiler: Compiler) -> str:
    lines = []
    rev_names = {v: k for k, v in compiler.names.items()}
    for index, instr in enumerate(compiler.code):
        arg_str = ""
        if instr.arg is not None:
            if instr.op == "LOAD_CONST":
                arg_str = f"  {instr.arg:<4} ; const={compiler.consts[instr.arg]}"
            elif instr.op in ("LOAD_VAR", "STORE_VAR"):
                arg_str = f"  {instr.arg:<4} ; var={rev_names[instr.arg]}"
            else:
                arg_str = f"  {instr.arg}"
        lines.append(f"{index:2d}  {instr.op:<14}{arg_str}")
    return "\n".join(lines)
