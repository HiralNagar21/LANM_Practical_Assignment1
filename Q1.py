def input_matrix():
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))
    print("Enter elements of Matrix A:")
    A = []
    for i in range(rows):
        row = []
        for j in range(cols):
            val = int(input(f"A[{i+1},{j+1}]: "))
            row.append(val)
        A.append(row)
    return A, rows, cols


def display_matrix(matrix, name="Matrix"):
    print(f"\n{name}:")
    for row in matrix:
        for element in row:
            print(element, end="  ")
        print()


def scalar_multiplication(A, s):
    rows, cols = len(A), len(A[0])
    SA = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(A[i][j] * s)
        SA.append(row)
    return SA


def transpose(A, rows, cols):
    AT = []
    for i in range(cols):   # loop over columns
        row = []
        for j in range(rows):   # loop over rows
            row.append(A[j][i])
        AT.append(row)
    return AT


def add_matrices(M1, M2):
    if len(M1) != len(M2) or len(M1[0]) != len(M2[0]):
        return None
    result = []
    for i in range(len(M1)):
        row = []
        for j in range(len(M1[0])):
            row.append(M1[i][j] + M2[i][j])
        result.append(row)
    return result


# ---------------- MAIN PROGRAM ----------------
A, rows, cols = input_matrix()
s = int(input("Enter a scalar value: "))

SA = scalar_multiplication(A, s)
AT = transpose(A, rows, cols)

while True:
    print("\nMenu:")
    print("1. Display Matrix A")
    print("2. Scalar Multiplication (SA)")
    print("3. Transpose of A (AT)")
    print("4. Display SA + AT")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        display_matrix(A, "Matrix A")

    elif choice == "2":
        display_matrix(A, "Matrix A")       # <-- show A also
        display_matrix(SA, "Scalar Matrix SA")

    elif choice == "3":
        display_matrix(A, "Matrix A")       # <-- show A also
        display_matrix(AT, "Transpose AT")

    elif choice == "4":
        result = add_matrices(SA, AT)
        if result is None:
            print("Error: Dimensions of SA and AT do not match.")
        else:
            display_matrix(result, "SA + AT")

    elif choice == "5":
        print("Exiting program.")
        break

    else:
        print("Invalid choice!")

    cont = input("\nDo you want to continue? (yes/no): ").lower()
    if cont != "yes":
        print("Program Ended.")
        break
