# import sympy as sp
# import numpy as np
# import matplotlib.pyplot as plt

# def extreme_values_theorem(function, x, a, b):
#     function_derivative = sp.diff(function, x)
#     critical_points = sp.solve(sp.Eq(function_derivative, 0), x)
#     valid_points = []
#     for c in critical_points:
#         if c.is_real and a <= c <= b:
#             valid_points.append(c)
#     candidates = [a, b] + valid_points
#     values = [(c, float(function.subs(x, c))) for c in candidates]
#     min_point, min_value = values[0]
#     max_point, max_value = values[0]
#     for point, val in values[1:]:
#         if val < min_value:
#             min_point, min_value = point, val
#         if val > max_value:
#             max_point, max_value = point, val
#     return min_point, min_value, max_point, max_value

# def plot_function(function, x, a, b, min_point, min_value, max_point, max_value):
#     f_lambdified = sp.lambdify(x, function, "numpy")
#     X = np.linspace(a, b, 400)
#     Y = f_lambdified(X)
#     plt.figure(figsize=(7,5))
#     plt.plot(X, Y, label=f"f(x) = {function}")
#     plt.scatter([min_point, max_point], [min_value, max_value], color='red', zorder=5, label="Extrema")
#     plt.axvline(a, color='gray', linestyle="--", alpha=0.5)
#     plt.axvline(b, color='gray', linestyle="--", alpha=0.5)
#     plt.title("Extreme Value Theorem")
#     plt.xlabel("x")
#     plt.ylabel("f(x)")
#     plt.legend()
#     plt.grid(True)
#     plt.show()

# x = sp.Symbol('x')
# f = x**3 - 6*x**2 + 9*x + 1
# a, b = 0, 5

# min_point, min_value, max_point, max_value = extreme_values_theorem(f, x, a, b)

# print(f"Minimum value f({min_point}) = {min_value}")
# print(f"Maximum value f({max_point}) = {max_value}")

# plot_function(f, x, a, b, min_point, min_value, max_point, max_value)



import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

# def mean_value_theorem(func_expr, a, b):
#     x = sp.symbols('x')
#     derivative = sp.diff(func_expr, x)
#     secant_slope = (func_expr.subs(x, b) - func_expr.subs(x, a)) / (b - a)
#     c_candidates = sp.solve(sp.Eq(derivative, secant_slope), x)
#     c_values = []
#     for c in c_candidates:
#         if c.is_real and a < c < b:
#             c_values.append(float(c))
#     return c_values, float(secant_slope)

# def plot_mvt(func_expr, a, b, c_values, secant_slope):
#     x = sp.symbols('x')
#     func = sp.lambdify(x, func_expr, "numpy")
#     X = np.linspace(a, b, 400)
#     Y = func(X)
#     plt.plot(X, Y, label=f"f(x) = {func_expr}")
#     secant_Y = secant_slope * (X - a) + func(a)
#     plt.plot(X, secant_Y, '--', color='green', label="Secant line")
#     for c in c_values:
#         tangent_slope = float(sp.diff(func_expr, x).subs(x, c))
#         tangent_Y = tangent_slope * (X - c) + func(c)
#         plt.plot(X, tangent_Y, '--', color='orange', label=f"Tangent at c={c:.5f}")
#         plt.scatter(c, func(c), color='red')
#         plt.axvline(c, color='red', linestyle=':', alpha=0.5)
#     plt.title("Mean Value Theorem")
#     plt.xlabel("x")
#     plt.ylabel("f(x)")
#     plt.legend()
#     plt.grid(True)
#     plt.show()

# x = sp.symbols('x')
# func_expr = x**3 - 3*x + 1
# a, b = 0, 2
# c_values, secant_slope = mean_value_theorem(func_expr, a, b)
# print("c values where f'(c) equals secant slope:", [f"{c:.5f}" for c in c_values])
# plot_mvt(func_expr, a, b, c_values, secant_slope)


# def intermediate_value_theorem(func, a, b, step=0.00001):
#     if func(a) * func(b) > 0:
#         print("IVT does not guarantee a root in this interval.")
#         return None
#     x = a
#     while x <= b:
#         if abs(func(x)) < step:
#             return x
#         x += step
#     print("No root found in the interval with given step size.")
#     return None

# def plot_ivt(func, a, b, c):
#     X = np.linspace(a, b, 400)
#     Y = func(X)
#     plt.plot(X, Y, label="f(x)")
#     plt.axhline(0, color='green', linestyle='--', label="f(x) = 0")
#     if c is not None:
#         plt.scatter(c, func(c), color='red', label=f"c ≈ {c:.5f}")
#         plt.axvline(c, color='red', linestyle=':', alpha=0.5)
#     plt.title("Intermediate Value Theorem")
#     plt.xlabel("x")
#     plt.ylabel("f(x)")
#     plt.legend()
#     plt.grid(True)
#     plt.show()

# def my_function(x):
#     return x**3 - x - 2

# a, b = 1, 2
# c = intermediate_value_theorem(my_function, a, b)
# if c is not None:
#     print(f"Approximate c where f(c) = 0: {c:.5f}")
#     print(f"Value at c: {my_function(c):.5f}")
#     plot_ivt(my_function, a, b, c)



def extreme_values_theorem(func_expr, a, b):
    x = sp.symbols('x')
    derivative = sp.diff(func_expr, x)
    critical_points = sp.solve(sp.Eq(derivative, 0), x)
    valid_points = [c for c in critical_points if c.is_real and a <= c <= b]
    candidates = [a, b] + valid_points
    values = [(float(c), float(func_expr.subs(x, c))) for c in candidates]
    min_point, min_value = min(values, key=lambda t: t[1])
    max_point, max_value = max(values, key=lambda t: t[1])
    return min_point, min_value, max_point, max_value

def mean_value_theorem(func_expr, a, b):
    x = sp.symbols('x')
    derivative = sp.diff(func_expr, x)
    secant_slope = (func_expr.subs(x, b) - func_expr.subs(x, a)) / (b - a)
    c_candidates = sp.solve(sp.Eq(derivative, secant_slope), x)
    c_values = [float(c) for c in c_candidates if c.is_real and a < c < b]
    return c_values, float(secant_slope)

def plot_comparison(func_expr, a, b, evt_points, mvt_points):
    x = sp.symbols('x')
    func = sp.lambdify(x, func_expr, "numpy")
    X = np.linspace(a, b, 400)
    Y = func(X)

    plt.figure(figsize=(8,6))
    plt.plot(X, Y, label=f"f(x) = {func_expr}")

    min_point, min_value, max_point, max_value = evt_points
    plt.scatter([min_point, max_point], [min_value, max_value], 
                color='blue', zorder=5, label="EVT extrema")

    for c in mvt_points[0]:
        plt.scatter(c, func(c), color='red', zorder=5, label=f"MVT point c={c:.3f}")

    plt.axhline(0, color='gray', linestyle="--", alpha=0.5)
    plt.axvline(a, color='gray', linestyle="--", alpha=0.5)
    plt.axvline(b, color='gray', linestyle="--", alpha=0.5)

    plt.title("Comparison of EVT and MVT Points")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.legend()
    plt.grid(True)
    plt.show()

x = sp.symbols('x')
f = x**4 - 4*x**3 + 10
a, b = 0, 3

evt_points = extreme_values_theorem(f, a, b)
mvt_points = mean_value_theorem(f, a, b)

print(f"EVT Minimum: f({evt_points[0]}) = {evt_points[1]}")
print(f"EVT Maximum: f({evt_points[2]}) = {evt_points[3]}")
print("MVT c values:", [f"{c:.5f}" for c in mvt_points[0]])

plot_comparison(f, a, b, evt_points, mvt_points)
