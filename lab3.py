# import math

# def function (x):
#     return math.sqrt(1 + math.sin(x)) - (3*x)

# def bisectionMethod (a,b,num_iterations):
#     if (function(a) * function(b) >= 0):
#         print("The root doesn't exsists in this interval")
#         return
    
#     for i in range (num_iterations):
#         c = (a+b)/2
        
#         if (function(c) == 0):
#             print('The root of function is ', c)
        
#         if (function(a) * function(c) < 0):
#             b = c
            
#         else:
#             a = c    
                  
# bisectionMethod(0, 1, 100)

# Q1 a
# def f(x):
#     return x**3 - 9*x + 1

# def bisection(a, b, iterations, tolerance=1e-6):
#     if f(a) * f(b) >= 0:
#         print("The root doesn't exist in this interval")
#         return None

#     for i in range(iterations):
#         c = (a + b) / 2 

#         if f(c) == 0:
#             return c

#         if f(a) * f(c) < 0:
#             b = c
#         else:
#             a = c

#         if abs(b - a) < tolerance:
#             break

#     return c
# root = bisection(2, 4, 100)
# print("Approximate root in [2,4] is:", root)




# def function3 (x):
#     return x**2 - 4

# def bisectionMethod3 (a,b,num_iterations):
#     if (function3(a) * function3(b) >= 0):
#         print("The root doesn't exsists in this interval")
#         return
    
#     for _ in range (num_iterations):
#         c = (a+b)/2
        
#         if (function3(c) == 0):
#             print('The root of function is ', c)
        
#         if (function3(a) * function3(c) < 0):
#             b = c
            
#         else:
#             a = c    
                  
# bisectionMethod3(1, 3, 10)


# def function(x):
#   return  (x - 4)**2 * (x + 2)

# def bisection_method(a, b, num_iterations):
#   c=0
  
#   if(function(a) * function(b) >= 0):
#     print("The root doesnot exist in this interval")
#     return


#   for _ in range (num_iterations):
#     c = a - ((function(a) * (b-a)) / (function(b) - function(a)))
#     if(function(c) == 0):
#       print("the root of fucntion is  : ",c)
#       return 
  
#     if(function(a) * function(c) <0):
#       b = c 
    
#     else:
#       a = c
#   print("the root of fucntion is  : ",c)

# bisection_method(-2.5, -1, 100)


# def function(x):
#   return  math.exp(x) * (3.2 * math.sin(x) - 0.5 * math.cos(x))


# def false_method(a, b, num_iterations):
#   if(function(a) * function(b) >= 0):
#     print("The root doesnot exist in this interval")
#     return
#   c=0
#   for _ in range (num_iterations):
#     c = a - (function(a) * (b - a)) / (function(b) - function(a))

#     if(function(a) * function(c) <0):
#       b = c 
    
#     else:
#       a = c
#   print("the root of fucntion is  : ",c)
      
# false_method(3, 4, 10)



# ------------------------------
# Question (a)
# f(x) = (x-4)^2 / (x+2)
# ------------------------------

# def f(x):
#     return ((x - 4)**2) / (x + 2)

# def false_position_a(a, b, num_iterations):
#     if f(a) * f(b) >= 0:
#         print("The root does not exist in this interval")
#         return None
    
#     c = a
#     for _ in range(num_iterations):
#         c = a - (f(a) * (b - a)) / (f(b) - f(a))
        
#         if f(a) * f(c) < 0:
#             b = c
#         else:
#             a = c
    
#     return c

# root_a = false_position_a(-2.5, -1.0, 20)
# print("Approximate root of (x-4)^2/(x+2) in [-2.5, -1.0] is:", root_a)




import math

# ------------------------------
# Question (b)
# f(x) = e^x * (3.2sin(x) - 0.5cos(x))
# ------------------------------

# def f(x):
#     return math.exp(x) * (3.2 * math.sin(x) - 0.5 * math.cos(x))

# def false_position(a, b, num_iterations):
#     if f(a) * f(b) >= 0:
#         print("The root does not exist in this interval")
#         return None
    
#     c = a
#     for _ in range(num_iterations):
#         c = a - (f(a) * (b - a)) / (f(b) - f(a))
        
#         if f(a) * f(c) < 0:
#             b = c
#         else:
#             a = c
    
#     return c

# root_b = false_position(3, 4, 20)
# print("Approximate root of e^x*(3.2sin(x)-0.5cos(x)) in [3,4] is:", root_b)

