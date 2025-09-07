def input_matrix():
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))
    print("Enter elements row-wise:")
    matrix = []
    for i in range(rows):
        row = []
        for j in range(cols):
            val = int(input(f"Element [{i+1},{j+1}]: "))
            row.append(val)
        matrix.append(row)
    return matrix, rows, cols


def display_matrix(matrix, rows, cols):
    print("Matrix:")
    for i in range(rows):
        for j in range(cols):
            print(matrix[i][j], end="\t")
        print()


def display_diagonal(matrix, rows, cols):
    if rows != cols:
        print("Error: Not a square matrix")
        return
    print("Diagonal elements:", end=" ")
    for i in range(rows):
        print(matrix[i][i], end=" ")
    print()


def trace_matrix(matrix, rows, cols):
    if rows != cols:
        print("Error: Not a square matrix")
        return
    trace = 0
    for i in range(rows):
        trace += matrix[i][i]
    print("Trace of matrix:", trace)


def determinant_3x3(matrix, rows, cols):
    if rows != 3 or cols != 3:
        print("Error: Determinant can be calculated only for 3×3 matrix")
        return
    det = (matrix[0][0] * ((matrix[1][1] * matrix[2][2]) - (matrix[1][2] * matrix[2][1])) 
         - matrix[0][1] * ((matrix[1][0] * matrix[2][2]) - (matrix[1][2] * matrix[2][0])) 
         + matrix[0][2] * ((matrix[1][0] * matrix[2][1]) - (matrix[1][1] * matrix[2][0])))
    print("Determinant of matrix:", det)


# -------- Main Program --------
matrix, rows, cols = input_matrix()

while True:
    print("\nMenu:")
    print("a) Display matrix")
    print("b) Display Diagonal elements")
    print("c) Display Trace")
    print("d) Display Determinant (3x3 only)")
    choice = input("Enter your choice (a/b/c/d): ")

    if choice == "a":
        display_matrix(matrix, rows, cols)
    elif choice == "b":
        display_diagonal(matrix, rows, cols)
    elif choice == "c":
        trace_matrix(matrix, rows, cols)
    elif choice == "d":
        determinant_3x3(matrix, rows, cols)
    else:
        print("Invalid choice")

    cont = input("Do you want to continue? (Yes/no): ").lower()
    if cont != "yes":
        print("Program Ends")
        break
