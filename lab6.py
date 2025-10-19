# n = 5
# x = [0.10, 0.15, 0.20, 0.25, 0.30]
# y1 = [0.1003, 0.1511, 0.2027, 0.2553, 0.3093]
# y = []

# def display_forward_diff(x, y, n):
#     for i in range(n):
#         print(x[i], end="\t")
#         for j in range(n - i):
#             print(round(y[i][j], 6), end="\t")
#         print("_")

# def interpolate(x, y, n, value):
#     sum = y[0][0]
#     u = (value - x[0]) / (x[1] - x[0])
#     for i in range(1, n):
#         sum = sum + (calculate_u(u, i) * y[0][i] / factorial(i))
#     return round(sum, 6)

# def calculate_u(u, n):
#     temp = u
#     for i in range(1, n):
#         temp = temp * (u - i)
#     return temp

# def factorial(n):
#     f = 1
#     for i in range(2, n + 1):
#         f *= i
#     return f

# for i in range(n):
#     y_val = y1[i]
#     y.append([0] * n)
#     y[i][0] = y_val

# for i in range(1, n):
#     for j in range(n - i):
#         y[j][i] = y[j + 1][i - 1] - y[j][i - 1]

# print("\nForward difference table:")
# display_forward_diff(x, y, n)

# value = 0.12
# result = interpolate(x, y, n, value)
# print(f"Interpolated value at {value} is approx {result}")



# n = 5
# x = [1891, 1901, 1911, 1921, 1931] 
# y1 = [46, 66, 81, 93, 101]
# y = []

# def display_forward_diff(x, y, n):
#     for i in range(n):
#         print(x[i], end="\t")
#         for j in range(n - i):
#             print(round(y[i][j], 6), end="\t")
#         print("_")

# def interpolate(x, y, n, value):
#     sum = y[0][0]
#     u = (value - x[0]) / (x[1] - x[0])
#     for i in range(1, n):
#         sum = sum + (calculate_u(u, i) * y[0][i] / factorial(i))
#     return round(sum, 6)

# def calculate_u(u, n):
#     temp = u
#     for i in range(1, n):
#         temp = temp * (u - i)
#     return temp

# def factorial(n):
#     f = 1
#     for i in range(2, n + 1):
#         f *= i
#     return f

# for i in range(n):
#     y_val = y1[i]
#     y.append([0] * n)
#     y[i][0] = y_val

# for i in range(1, n):
#     for j in range(n - i):
#         y[j][i] = y[j + 1][i - 1] - y[j][i - 1]

# print("\nForward difference table:")
# display_forward_diff(x, y, n)

# value = 1895
# result = interpolate(x, y, n, value)
# print(f"Interpolated value at {value} is approx {result}")




# n = 5
# x = [50,100,150,200,250]
# y1 = [618,724,805,906,1032]
# y = []

# def display_back_diff(x,y,n):
#     for i in range(n):
#         print(x[i],end="\t")
#         for j in range(i+1):
#             print(y[i][j], end="\t")
#         print("_")

# def interpolate(x,y,n,value):
#     sum = y[n-1][0]
#     u = (value - x[n-1])/(x[1]-x[0])
#     for i in range(1,n):
#         sum += (calculate_u(u,i)*y[n-1][i] / factorial(i))
#     return round(sum,6)

# def calculate_u(u, n):
#     temp = u
#     for i in range(1, n):
#         temp = temp * (u + i)
#     return temp

# def factorial(n):
#     f=1
#     for i in range(2,n+1):
#         f*=i
#     return f

# for i in range(n):
#     y_val = y1[i]
#     y.append([0] * n)
#     y[i][0] = y_val


# for i in range(1,n):
#     for j in range(n-1,i-1,-1):
#         y[j][i] = y[j][i-1]-y[j-1][i-1]
    
# print("\n backward diff table:")
# display_back_diff(x,y,n)

# value = 300
# result = interpolate(x,y,n,value)
# print(f"interpolated value at {value} is approx {result}")




n = int(input("enter no of data points"))
x=[]
y=[]

def display_back_diff(x,y,n):
    for i in range(n):
        print(x[i],end="\t")
        for j in range(i+1):
            print(y[i][j], end="\t")
        print("_")

def interpolate(x,y,n,value):
    sum = y[n-1][0]
    u = (value - x[n-1])/(x[1]-x[0])
    for i in range(1,n):
        sum += (calculate_u(u,i)*y[n-1][i] / factorial(i))
    return round(sum,6)

def calculate_u(u, n):
    temp = u
    for i in range(1, n):
        temp = temp * (u + i)
    return temp

def factorial(n):
    f=1
    for i in range(2,n+1):
        f*=i
    return f

for i in range(n):
    x_val = float(input(f"Enter x[{i}]:"))
    y_val = float(input(f"Enter y[{i}]:"))
    x.append(x_val)
    y.append([0]*n)
    y[i][0] = y_val


for i in range(1,n):
    for j in range(n-1,i-1,-1):
        y[j][i] = y[j][i-1]-y[j-1][i-1]
    
print("\n backward diff table: ")
display_back_diff(x,y,n)

value = float(input("enter val to interpret"))
result = interpolate(x,y,n,value)
print(f"interpolated value at {value} is approx {result}")








# n = 5
# x = [1891, 1901, 1911, 1921, 1931] 
# y1 = [46, 66, 81, 93, 101]
# y = []

# def display_back_diff(x,y,n):
#     for i in range(n):
#         print(x[i],end="\t")
#         for j in range(i+1):
#             print(y[i][j], end="\t")
#         print("_")

# def interpolate(x,y,n,value):
#     sum = y[n-1][0]
#     u = (value - x[n-1])/(x[1]-x[0])
#     for i in range(1,n):
#         sum += (calculate_u(u,i)*y[n-1][i] / factorial(i))
#     return round(sum,6)

# def calculate_u(u, n):
#     temp = u
#     for i in range(1, n):
#         temp = temp * (u + i)
#     return temp

# def factorial(n):
#     f=1
#     for i in range(2,n+1):
#         f*=i
#     return f

# for i in range(n):
#     y_val = y1[i]
#     y.append([0] * n)
#     y[i][0] = y_val


# for i in range(1,n):
#     for j in range(n-1,i-1,-1):
#         y[j][i] = y[j][i-1]-y[j-1][i-1]
    
# print("\n backward diff table:")
# display_back_diff(x,y,n)

# value = 1925
# result = interpolate(x,y,n,value)
# print(f"interpolated value at {value} is approx {result}")