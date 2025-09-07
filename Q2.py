def input_matrix(name):
    rows = int(input(f"Enter number of rows for {name}: "))
    cols = int(input(f"Enter number of columns for {name}: "))
    print(f"Enter elements of {name} (row-wise):")
    matrix = []
    for i in range(rows):
        row = []
        for j in range(cols):
            val = int(input(f"{name}[{i+1},{j+1}]: "))
            row.append(val)
        matrix.append(row)
    return matrix, rows, cols


def display_matrix(matrix, name):
    print(f"\n{name}:")
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            print(matrix[i][j], end=" ")
        print()


def multiply_matrices(A, B):
    if len(A[0]) != len(B):
        return None
    result = []
    for i in range(len(A)):
        row = []
        for j in range(len(B[0])):
            total = 0
            for k in range(len(B)):
                total += A[i][k] * B[k][j]
            row.append(total)
        result.append(row)
    return result


def hadamard_product(A, B):
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        return None
    result = []
    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(A[i][j] * B[i][j])
        result.append(row)
    return result


# ---- Main Program ----
A, r1, c1 = input_matrix("Matrix A")
B, r2, c2 = input_matrix("Matrix B")

while True:
    print("\nMenu:")
    print("a) Display matrix A and B")
    print("b) Multiply A * B")
    print("c) Hadamard Product A .* B")

    option = input("Enter choice (a/b/c): ").lower()

    if option == 'a':
        display_matrix(A, "Matrix A")
        display_matrix(B, "Matrix B")

    elif option == 'b':
        result = multiply_matrices(A, B)
        if result is None:
            print("Error: Matrix multiplication not possible (columns of A != rows of B).")
        else:
            display_matrix(A, "Matrix A")
            display_matrix(B, "Matrix B")
            display_matrix(result, "Result of A * B")

    elif option == 'c':
        result = hadamard_product(A, B)
        if result is None:
            print("Error: Hadamard product requires same dimensions.")
        else:
            display_matrix(A, "Matrix A")
            display_matrix(B, "Matrix B")
            display_matrix(result, "Result of Hadamard Product (A ⨀ B)")

    else:
        print("Invalid choice! Please enter a/b/c.")

    choice = input("\nDo you want to continue? (yes/no): ")
    if choice.lower() != "yes":
        print("Program Ends")
        break
