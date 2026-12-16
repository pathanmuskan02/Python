# Recursion
# Pass by object refference - immutable data types
def f(x):
    print(id(x))
    x = x + 10
    print(id(x))
    print(x)
    return x
a = 100
print(id(a))
f(a)

# Pass by object refference - mutable data types
def f1(x):
    print(id(x))
    x.append(100)
    print(id(x))
b = [10,20,30,40]
print(id(b))
f1(b)

# Pass by object refference - mutable data types - reassignment
def f1(x):
    print(id(x))
    x = [10,20,30,40]
    # x.append(100)
    print(id(x))
b = [10,20,30,40]
print(id(b))
f1(b)

# Recursion
def factorial(n):
    # base condition
    if n==1 or n==0:
        return 1
    # recursive function call
    return n*factorial(n-1)
z=factorial(6)
print(z)
       
# def f(n):
#     return n+f(n-1)
# f(500) # maximum recursion depth exceeded
         # or 
         #recursion
# def factorial(n):
#     if n==1:
#         return 1
#     return n*factorial(n-1)
# z=factorial(5)
# print(z)

def fact(n):
       #base condition
    if n==1 or n==0:
         return 1
        #recursion function call
    return n*fact(n-1)
z=fact(6)
print(z)

# add n natural numbers using recursion
def natural_num(n):
    if n==1:
        return 1
    return n + natural_num(n-1)
z = natural_num(10)
print(z)

# add even natural numbr using recursion
def n_natural_sum_even(n):
    if n%2==0:
        if n==2:
            return 2
        return n+ n_natural_sum_even(n-2)
    else:
        if n==1:
            return 1
        return n + n_natural_sum_even
n_natural_sum_even(10)