# def calculate_product_term(i, value, x):
#     product = 1
#     for j in range(i):
#         product *= (value - x[j])
#     return product

# def calculate_divided_difference_table(x, y, n):
#     for i in range(1, n):
#         for j in range(n - i):
#             y[j][i] = (y[j][i - 1] - y[j + 1][i - 1]) / (x[j] - x[i + j])
#     return y

# def apply_newton_formula(value, x, y, n):
#     result = y[0][0]
#     for i in range(1, n):
#         result += calculate_product_term(i, value, x) * y[0][i]
#     return result

# def display_divided_difference_table(y, n):
#     for i in range(n):
#         for j in range(n - i):
#             print(round(y[i][j], 4), "\t", end=" ")
#         print("")

# n = int(input("Enter number of data points: "))

# x = []
# y = [[0 for _ in range(n)] for _ in range(n)]

# for i in range(n):
#     x_val = float(input(f"Enter x[{i}]: "))
#     y_val = float(input(f"Enter y[{i}]: "))
#     x.append(x_val)
#     y[i][0] = y_val

# y = calculate_divided_difference_table(x, y, n)

# print("\nDivided Difference Table:")
# display_divided_difference_table(y, n)

# value = float(input("\nEnter the value to interpolate: "))
# interpolated_value = apply_newton_formula(value, x, y, n)

# print("\nInterpolated value at", value, "is approximately", round(interpolated_value, 4))




# def lagrange_inter(x_value, x, y):
#     result = 0.0
#     n = len(x)

#     for i in range(n):
#         term = y[i]
#         for j in range(n):
#             if j != i:
#                 term *= (x_value - x[j]) / (x[i] - x[j])
#         result += term
#     return result

# n = int(input("Enter number of points: "))
# x = []
# y = []
# for i in range(n):
#     x_val = float(input(f"Enter x[{i}]: "))
#     y_val = float(input(f"Enter y[{i}]: "))
#     x.append(x_val)
#     y.append(y_val)

# value = float(input("\nEnter the value to interpolate: "))
# interpolated_value = lagrange_inter(value, x, y)

# print("\nInterpolated value at", value, "is approximately", round(interpolated_value, 4))




import pandas as pd
def lagrange_inter(x_value, x, y):
    result = 0.0
    n = len(x)
    for i in range(n):
        term = y[i]
        for j in range(n):
            if j != i:
                term *= (x_value - x[j]) / (x[i] - x[j])
        result += term
    return result
data = pd.read_excel('salary-data-11102025-070157pm.xlsx')
x = data['YearsExperience'].tolist()
y = data['Salary'].tolist()
value = float(input("Enter the years of experience to predict salary: "))
predicted_salary = lagrange_inter(value, x, y)
print(f"\nPredicted Salary for {value} years of experience is approximately: Rs. {round(predicted_salary, 2)}")
