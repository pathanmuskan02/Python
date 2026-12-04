# Loops (for and while)

for i in range(1,11):
    print(i,end=" ")

lst = [10,20,30,40,50]
for num in lst:
    print(num,end=" ")

for index in range(len(lst)):
    print(lst[index],end=" ")

even_lst = []
odd_lst = []
for i in range(1,11):
    if i%2==0:
        even_lst.append(i)
    else:
        odd_lst.append(i)
print(even_lst)
print(odd_lst)

for i in range(10):
    if i==4:
        break
    print(i,end=" ")

for i in range(10):
    if i==4:
        continue
    print(i,end=" ")

for i in range(10):
    if i==4:
        pass
    print(i,end=" ")

# assert 11%2==0  # assert will be used in testing
# print("even")

# while loop
i = 5
while i<=5:
    print(i,end = " ")
    i+=1 # i = i+1
print()
print(i)

i = 1
while i>=5:
    print(i,end = " ")
    i+=1 # i = i+1
print()
print(i)

# for with else
for i in range(10):
    if i==5:
        break
    print(i)
else:
    print('loop completed')