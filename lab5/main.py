from random import randint

def create_matrix(rows, cols, low=-5, high=5):
    return [[randint(low, high) for _ in range(cols)] for _ in range(rows)]

def print_matrix(matr, title):
    print(title)
    for row in matr:
        print(" ".join(f"{el:6d}" for el in row))
    print()

def multiply_matrices(a, b):
    rows_a = len(a)
    cols_a = len(a[0])
    rows_b = len(b)
    cols_b = len(b[0])

    if cols_a != rows_b:
        return None

    c = [[0 for _ in range(cols_b)] for _ in range(rows_a)]
    for i in range(rows_a):
        for k in range(cols_b):
            s = 0
            for j in range(cols_a):
                s += a[i][j] * b[j][k]
            c[i][k] = s
    return c

def main():
    r1 = int(input("Число строк матрицы A:\n "))
    c1 = int(input("Число столбцов матрицы A:\n "))
    r2 = int(input("Число строк матрицы B: \n"))
    c2 = int(input("Число столбцов матрицы B:\n "))

    matr_a = create_matrix(r1, c1)
    matr_b = create_matrix(r2, c2)

    print_matrix(matr_a, "Матрица A:")
    print_matrix(matr_b, "Матрица B:")

    matr_c = multiply_matrices(matr_a, matr_b)
    if matr_c is None:
        print("Умножение невозможно: число столбцов A не равно числу строк B.")
    else:
        print_matrix(matr_c, "Результат произведения C = A * B:")

if __name__ == "__main__":
    main()
