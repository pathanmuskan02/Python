# Problems on loops
# factors
num = int(input("enter a number:"))
for factor in range(1,num+1):
    if num%factor==0:
        print(factor)

# count odd numbers in factors
num = int(input("enter a number:"))
count = 0
for factor in range(1,num+1):
    if num%2!=0:
        count = count+1
print(count)

# prime number
number = int(input())
count = 0
for i in range(1,num+1):
    if number%i==0:
        count += 1
if count == 2:
    print("Prime")
else:
    print("Not a Prime")

# Perfect number
number = int(input())
sum = 0
for i in range(1, number):
    if number % i == 0:
        sum += i
if sum == number:
    print("Perfect Number")
else:
    print("Not a Perfect Number")

# finding minimum element in list
lst = [26,45,7,90,4,78,5,123,-1]
mini = lst[0]  # float('inf')
for num in lst:
    if num<mini:
        mini = num
print(mini)

# finding maximum element in list
lst = [26,45,7,90,4,78,5,123,-1]
maxi = lst[0]  # float('inf')
for num in lst:
    if num>maxi:
        maxi = num
print(maxi)


print(min(lst))
print(max(lst))
print(sum(lst))
print(len(lst))
# Adding elements in lst without using sum function
lst = [1,2,3,4,5]
summ = 0
for num in lst:
    summ += num
print(summ)

# Finding length of elements without using len
lst = [1,2,3,4,5]
length = 0
for num in lst:
    length+=1
print(length)