import numpy as np

import utils.transport
import utils.session
def input_matrix(name):
    rows = int(input(f"Enter number of rows for {name}: "))
    cols = int(input(f"Enter number of columns for {name}: "))
    print(f"Enter elements row by row for {name}:")
    elements = []
    for i in range(rows):
        row = list(map(float, input(f"Row {i+1}: ").split()))
        elements.append(row)
    return np.array(elements)
A = input_matrix("Matrix A")
B = input_matrix("Matrix B")

print("\nMatrix A:")
print(A)

print("\nMatrix B:")
print(B)

# Addition
print("\nAddition (A + B):")
print(A + B)

# Subtraction
print("\nSubtraction (A - B):")
print(A - B)

# Multiplication
print("\nMultiplication (A × B):")
print(np.dot(A, B))

print("\nDivision (A × B⁻¹):")
B_inv = np.linalg.inv(B)
print(np.dot(A, B_inv))
