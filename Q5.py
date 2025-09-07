def input_matrix():
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))
    M = []
    print("Enter elements row-wise:")
    for i in range(rows):
        row = []
        for j in range(cols):
            val = int(input(f"Element [{i+1},{j+1}]: "))
            row.append(val)
        M.append(row)
    return M, rows, cols


def display_matrix(M):
    rows = len(M)
    cols = len(M[0])
    for i in range(rows):
        for j in range(cols):
            print(f"{M[i][j]:5}", end=" ")
        print()


def determinant_3x3(M):
    if len(M) != 3 or len(M[0]) != 3:
        print("Error: Determinant is only defined for 3x3 matrices here.")
        return None
    det = (M[0][0] * (M[1][1]*M[2][2] - M[1][2]*M[2][1])
         - M[0][1] * (M[1][0]*M[2][2] - M[1][2]*M[2][0])
         + M[0][2] * (M[1][0]*M[2][1] - M[1][1]*M[2][0]))
    return det


def get_minor(M, i, j):
    return [row[:j] + row[j+1:] for idx, row in enumerate(M) if idx != i]


def cofactor_matrix(M):
    n = len(M)
    cof = []
    for i in range(n):
        row = []
        for j in range(n):
            minor = get_minor(M, i, j)
            # determinant of 2x2 minor
            if len(minor) == 2:
                det_minor = minor[0][0]*minor[1][1] - minor[0][1]*minor[1][0]
            else:
                det_minor = determinant_3x3(minor) if len(minor) == 3 else 0
            row.append(((-1)**(i+j)) * det_minor)
        cof.append(row)
    return cof


def transpose_matrix(M):
    return [[M[j][i] for j in range(len(M))] for i in range(len(M[0]))]


def adjoint_matrix(M):
    return transpose_matrix(cofactor_matrix(M))


def inverse_matrix(M):
    det = determinant_3x3(M)
    if det == 0:
        print("Error: Non-invertible matrix (determinant = 0)")
        return None
    adj = adjoint_matrix(M)
    n = len(M)
    inv = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(adj[i][j] / det)
        inv.append(row)
    return inv


# ---------- MAIN MENU ----------
M, rows, cols = input_matrix()

while True:
    print("\nMenu:")
    print("a) Display matrix")
    print("b) Display determinant of 3x3 matrix")
    print("c) Display cofactor of the matrix")
    print("d) Display adjoint of the matrix")
    print("e) Display inverse of the matrix")
    print("f) Error if not square matrix or non-invertible")

    choice = input("Enter choice (a-f): ").lower()

    if choice == "a":
        display_matrix(M)

    elif choice == "b":
        if rows == cols == 3:
            det = determinant_3x3(M)
            print("Determinant =", det)
        else:
            print("Error: Matrix must be 3x3")

    elif choice == "c":
        if rows == cols:
            cof = cofactor_matrix(M)
            print("Cofactor Matrix:")
            display_matrix(cof)
        else:
            print("Error: Not a square matrix")

    elif choice == "d":
        if rows == cols:
            adj = adjoint_matrix(M)
            print("Adjoint Matrix:")
            display_matrix(adj)
        else:
            print("Error: Not a square matrix")

    elif choice == "e":
        if rows == cols == 3:
            inv = inverse_matrix(M)
            if inv:
                print("Inverse Matrix:")
                display_matrix(inv)
        else:
            print("Error: Inverse only implemented for 3x3 square matrix")

    elif choice == "f":
        if rows != cols:
            print("Error: Not a square matrix")
        elif determinant_3x3(M) == 0:
            print("Error: Non-invertible matrix (determinant = 0)")
        else:
            print("Matrix is square and invertible.")

    cont = input("Do you want to continue? (Yes/No): ").lower()
    if cont != "yes":
        print("Program Ends.")
        break
