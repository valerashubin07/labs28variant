import os

base = os.path.dirname(os.path.abspath(__file__))
in_path = os.path.join(base, "lab5_in.txt")
out_path = os.path.join(base, "lab5_out.txt")

with open(in_path, "w", encoding="utf-8") as f:
    f.write("# Матрица A (2x3)\n2 3\n1 2 3\n4 5 6\n# Матрица B (3x2)\n3 2\n7 8\n9 1\n2 3\n")

with open(in_path, "r", encoding="utf-8") as f:
    lines = [l.strip() for l in f if l.strip() and not l.startswith("#")]

r1, c1 = map(int, lines[0].split())
a = [list(map(int, lines[1 + i].split())) for i in range(r1)]
r2, c2 = map(int, lines[1 + r1].split())
b = [list(map(int, lines[2 + r1 + i].split())) for i in range(r2)]

c = [[sum(a[i][j] * b[j][k] for j in range(c1)) for k in range(c2)] for i in range(r1)]

with open(out_path, "w", encoding="utf-8") as fo:
    fo.write("Матрица A:\n" + "\n".join(" ".join(f"{x:4d}" for x in r) for r in a) + "\n\n")
    fo.write("Матрица B:\n" + "\n".join(" ".join(f"{x:4d}" for x in r) for r in b) + "\n\n")
    fo.write("Произведение C = A * B:\n" + "\n".join(" ".join(f"{x:4d}" for x in r) for r in c) + "\n")

print("Lab6 Task5 готово -> lab5_out.txt")
