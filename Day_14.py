# Functional Arguments
# 1)Positional arguments
def function1(x,y):
    return x,y
#function(2)
# taking data from user
a = int(input())
b = int(input())
print(function1(a,b))

# 2)Keyword argument
def function2(x,y):
    print(x)
    print(y)
# taking input from user
a = int(input())
b = int(input())
print(function2(x=b,y=a))


# 3)Default arguments
def function3(x,y,z=0):
    return x+y+z
print(function3(10,20,30))
print(function3(100,300))

# 4)Variable Length arguments
def addition(*arg):
    print(type(arg))
    summ = 0
    for num in arg:
        summ+=num
    return summ
print(addition(10,20))
     # or (using sum function)
def addition(*arg):
    print(type(arg))
    # summ = 0
    # for num in arg:
     #   summ+=num
    return sum(arg)
print(addition(10,20))

# 5)Variable length keyword argument
def addition3(**kargs):  # kargs = key args
    print(type(kargs))
    return sum(kargs.values())
print(addition3(a=10,b=20,c=30))
        # or
def addition3(**kargs):  # kargs = key args
    print(type(kargs))
    summ = 0
    for val in kargs.values():
        summ+=val
    return sum(kargs.values())
print(addition3(a=10,b=20,c=30))