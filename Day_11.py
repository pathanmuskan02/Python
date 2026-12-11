# Nested loops
# square 4*4 star matrix
for r in range(4):
    for c in range(4):
        print("*",end = " ")
    print()

# taking input from user
rows = int(input())
colums = int(input())
for r in range(rows):
    for c in range(colums):
        print("*",end = " ")
    print()

# Hallow square
for i in range(4):
    for j in range(4):
        if i==0 or i==3 or j==0 or j==3:
            print("*",end = " ")
        else:
            print(" ",end = " ")
    print()

# diagnol star 
for i in range(5):
    for j in range(5):
        if (i==j) or (i+j) == (4): # 4 = range-1 (5-1) 
            print("*",end = " ")
        else:
            print(" ",end = " ")
    print()

n = 4
for i in range(1,n+1):
    for j in range(1,n+1):
        print(i,end=" ")
    print()

n = 4
for i in range(1,n+1):
    for j in range(1,n+1):
        print(j,end=" ")
    print()

n = 4
for i in range(n):
    print(" * " * n)

n=1
n1=1
for i in range(4):
    for j in range(4):
        if i%2==0:
            print(n*2,end=(" "))
            n+=1
        else:
            print((n1*2)-1,end=(" "))
            n1+=1
    print()
             # or
even = 2
odd = 1
#odd, even = 1,2
for i in range(4):
    for j in range(4):
        if i%2==0:
            print(odd,end = " ")
            odd+=2
        else:
            print(even,end = " ")
            even+=2
    print()