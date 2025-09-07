def input_matrix():
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))
    print("Enter matrix elements row-wise:")
    M = []
    for i in range(rows):
        row = []
        for j in range(cols):
            val = int(input(f"Element [{i+1},{j+1}]: "))
            row.append(val)
        M.append(row)
    return M, rows, cols


def display_matrix(M, rows, cols):
    print("Matrix:")
    for i in range(rows):
        for j in range(cols):
            print(M[i][j], end=" ")
        print()



def determinant(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    if n == 2:
        return M[0][0]*M[1][1] - M[0][1]*M[1][0]

    det = 0
    for c in range(n):
        minor = [row[:c] + row[c+1:] for row in (M[1:])]
        det += ((-1)**c) * M[0][c] * determinant(minor)
    return det


# Main Menu
M, rows, cols = input_matrix()

while True:
    print("\nMenu:")
    print("a) Display Matrix")
    print("b) Display Determinant of 4 × 4 Matrix")
    print("c) Display error if not a square matrix")

    choice = input("Enter your choice (a/b/c): ").lower()

    if choice == 'a':
        display_matrix(M, rows, cols)

    elif choice == 'b':
        if rows != cols:
            print("Error: Determinant cannot be calculated because the matrix is not square.")
        elif rows == cols == 4:
            print("Determinant =", determinant(M))
        else:
            print("Error: Determinant calculation is only for 4×4 matrix.")

    elif choice == 'c':
        if rows != cols:
            print("Error: Matrix is not square.")
        else:
            print("Matrix is square.")

    else:
        print("Invalid choice!")

    cont = input("\nDo you want to continue? (Yes/No): ").lower()
    if cont != "yes":
        print("Program Ends.")
        break
