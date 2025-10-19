import math

def funcc(x):
    return math.cos(x) - x * math.exp(x)
def derivfunc(x):
    return -math.sin(x) - math.exp(x) * (x + 1)
def newtonrapshon(x, tol=1e-5):
    prev_x = 0
    while abs(x - prev_x) > tol:
        prev_x = x
        x = x - (funcc(x) / derivfunc(x))
    print("approximate root is ","%.5f" % x)
initial_guess = 1
newtonrapshon(initial_guess)


# def funcc(x):
#     return x - 2 * math.sin(x) - 3

# def derivfunc(x):
#     return 1 - 2 * math.cos(x)

# def newtonrapshon(x, tol=1e-5):
#     prev_x = 0
#     while abs(x - prev_x) > tol:
#         prev_x = x
#         x = x - (funcc(x) / derivfunc(x))
#     print("approximate root is ","%.5f" % x)

# initial_guess = 4
# newtonrapshon(initial_guess)






# def g(x):
#     return (math.cos(x) + 1 )/3

# def fixed_point(x0, max=100, tol=1e-3):
#     for step in range(max):
#         x1 = g(x0)
#         if abs(x1 - x0) < tol:
#             return x1
#         x0 = x1
#     return x0

# x0 = 1.0
# root = fixed_point(x0)
# print("Fixed point:","%.3f"% root)



# def g(x):
#     return ((2*x**3) - (7*x**2) + 1)/6

# def fixed_point(x0, max=100, tol=1e-3):
#     for step in range(max):
#         x1 = g(x0)
#         if abs(x1 - x0) < tol:
#             return x1
#         x0 = x1
#     return x0 

# x0 = 1.0
# root = fixed_point(x0)
# print("Fixed point:","%.3f"% root)










