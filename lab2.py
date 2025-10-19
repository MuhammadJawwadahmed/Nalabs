# true_vals = [19.0098, 160.902, 65.0567, 76.9860]
# observed_vals = [20.0001, 166.802, 65.0001, 75.0000]
# for idx in range(len(true_vals)):
#     abs_err = abs(observed_vals[idx] - true_vals[idx])
#     rel_err = (abs_err / true_vals[idx]) * 100
#     print(f"True: {true_vals[idx]}, Observed: {observed_vals[idx]}")
#     print(f"Absolute Error: {abs_err:.4f}, Relative Error: {rel_err:.4f}\n")



# import math

# # --- SQUARE ---
# side = 145.09
# err_side = 0.001
# square_perim = 4 * side
# square_perim_err = 4 * err_side
# square_area = side ** 2
# square_area_err = 2 * side * err_side
# print("\n--- SQUARE ---")
# print(f"Perimeter: {square_perim:.2f} ± {square_perim_err:.4f}")
# print(f"Area:     {square_area:.2f} ± {square_area_err:.4f}")

# # --- CIRCLE ---
# radius = 324.90
# err_radius = 0.035
# circle_circ = 2 * math.pi * radius
# circle_circ_err = 2 * math.pi * err_radius
# circle_area = math.pi * radius ** 2
# circle_area_err = 2 * math.pi * radius * err_radius
# print("\n--- CIRCLE ---")
# print(f"Circumference: {circle_circ:.2f} ± {circle_circ_err:.4f}")
# print(f"Area:         {circle_area:.2f} ± {circle_area_err:.2f}")

# # --- TRIANGLE ---
# side1, err_side1 = 730.9, 0.003
# side2, err_side2 = 849.07, 0.007
# base, err_base = 756.07, 0.004
# height, err_height = 900.07, 0.005
# triangle_perim = side1 + side2 + base
# triangle_perim_err = err_side1 + err_side2 + err_base
# triangle_area = 0.5 * base * height
# triangle_area_err = 0.5 * (base * err_height + height * err_base)
# print("\n--- TRIANGLE ---")
# print(f"Perimeter: {triangle_perim:.2f} ± {triangle_perim_err:.4f}")
# print(f"Area:     {triangle_area:.2f} ± {triangle_area_err:.4f}")

# # --- TRAPEZIUM ---
# trap_side1, err_trap_side1 = 670.39, 0.153
# trap_side2, err_trap_side2 = 849.07, 0.027
# trap_side3, err_trap_side3 = 376.07, 0.174
# trap_side4, err_trap_side4 = 716.07, 0.014
# trap_height, err_trap_height = 231.07, 0.025
# trap_perim = trap_side1 + trap_side2 + trap_side3 + trap_side4
# trap_perim_err = err_trap_side1 + err_trap_side2 + err_trap_side3 + err_trap_side4
# trap_area = 0.5 * (trap_side2 + trap_side3) * trap_height
# trap_area_err = 0.5 * ((trap_side2 + trap_side3) * err_trap_height + trap_height * (err_trap_side2 + err_trap_side3))
# print("\n--- TRAPEZIUM ---")
# print(f"Perimeter: {trap_perim:.2f} ± {trap_perim_err:.4f}")
# print(f"Area:     {trap_area:.2f} ± {trap_area_err:.2f}")

# do same just change var names and printing style on console
# import math
# values = [57.90, 104.45, 66.90, 29.67, 53.67]

# def sqrt_newton(val, max_iter=30):
#     guess = val / 2
#     for _ in range(max_iter):
#         guess = 0.5 * (guess + val / guess)
#     return guess

# for v in values:
#     sqrt_lib = math.sqrt(v)
#     sqrt_custom = sqrt_newton(v)
#     diff = abs(sqrt_lib - sqrt_custom)
#     print(f"Value = {v:.2f} | math.sqrt = {sqrt_lib:.5f} | custom = {sqrt_custom:.5f} | diff = {diff:.2e}")



import math
def pi_taylor(num_terms):
    pi_approx = 0
    for i in range(num_terms):
        pi_approx += ((-1) ** i) / (2 * i + 1)
    return 4 * pi_approx
actual_pi = math.pi
term_counts = [10, 100, 1000, 10000]
print("\n--- PI Approximation using Taylor Series ---")
for count in term_counts:
    estimated_pi = pi_taylor(count)
    error = abs(actual_pi - estimated_pi)
    print(f"Number of Terms: {count}")
    print(f"Estimated PI   : {estimated_pi:.10f}")
    print(f"Actual PI      : {actual_pi:.10f}")
    print(f"Truncation Error: {error:.10e}\n")