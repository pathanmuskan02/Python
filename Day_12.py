# Patterns
# Right angle triangle
for i in range(1,5):
    for j in range(i):
        print("*",end = " ")
    print()
         # or
for i in range(1,5):
    for j in range(1,5):
        if i>=j:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

num = 1
for i in range(1,5):
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()

for i in range(1,5):
    for j in range(1,i+1):
        print(j,end=" ")
    print()

for i in range(1,5):
    for j in range(i):
        print(i,end =" ")
    print()

n = 4
for i in range(n):
    for j in range(n-i):
        print("*",end=" ")
    print()

n = 4
num = 1
for i in range(n):
    for j in range(n-i):
        print(num, end=" ")
        num += 1
    print()

# pyramid
n = 5
for i in range(n):
    #spaces
    for j in range(n-i-1):
        print(" ",end = " ")
    # stars
    for j in range(2*i+1):
        print("*",end = " ")
    print()

# invert pyramid
n = 5
for i in range(n):
    #spaces
    for j in range(i):
        print(" ",end = " ")
    for j in range(2*n - (2*i+1)):
        print("*",end = " ")
    print()


# pyramid
n = 5
for i in range(n):
    #spaces
    for j in range(n-i-1):
        print(" ",end = " ")
    # stars
    for j in range(2*i+1):
        print("*",end = " ")
    print()

# invert pyramid
n = n-1
for i in range(n):
    #spaces
    for j in range(i+1):
        print(" ",end = " ")
    for j in range(2*n - (2*i+1)):
        print("*",end = " ")
    print()
    