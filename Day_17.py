# List Comprehensions
l = [1, 2, 3, 4, 5]
result = []
for num in l:
    if num % 2 == 0:
        result.append(num)
print(result)

# Get every character in a list using list comprehension
nums = [10,2,5,7,-2,45,62]
r = [x for x in nums]
print(r)

# get every character in string using list comprehension
name = "muskan"
r = [ch for ch in name]
print(r)
# upper case
upper = [ch.upper() for ch in name]
print(upper)

# Conditional statements in list comprehension
l = [10,45,76,99,21,4,3,1,2]
even = [num for num in l if num%2==0]
print(even)
# easy way
# even = [i for i in range(1,11) if i%2 == 0]
# print(even)

# get all the even positioned elements in a tuple
t = (-2,45,72,11,1,3,38,14,61)
odd = [t[i] for i in range(len(t)) if i%2==0]
print(odd)

# if - else
arr = [1,2,3,4,5,6,7,8]
even_odd = ['even' if num%2==0 else 'odd' for num in arr]
print(even_odd)

# squares
square = [i**2 for i in range(1,11)]
print(square)

# Find the length of each string in a list
l = ["Python", "code", "program"]
lengths = [len(word) for word in l]
print(lengths)

#Extract numbers divisible by 3 and 5
l = [10, 15, 20, 30, 45, 50, 60]
result = [num for num in l if num % 3 == 0 and num % 5 == 0]
print(result)

#Extract all words having more than 5 characters
l = ["apple", "banana", "python", "program", "cat"]
result = [word for word in l if len(word) > 5]
print(result)

#Get all the vowels from the given string
s = "comprehension"
vowels = [ch for ch in s if ch in "aeiou"]
print(vowels)

# Find all prime numbers from 2 to 100
primes = [num for num in range(2, 101) if all(num % i != 0 for i in range(2, num))]
         # or
#primes = [n for n in range(2,101) if len([factor for factor in range(1,n+1) if n%factor==0])==2 ]
print(primes)

#(i+j+k)!=n using list comprehension
# x = 1
# y = 1
# z = 2
# n = 3
n = 3
l = [[i,j,k] for i in range(0,2) for j in range(0,2) for k in range(0,3) if (i+j+k)!=n]
print(l)

# without list comprehension
n = 3
l = []
for i in range(0,2):  #(x+1 =2)
    for j in range(0,2): #(y+1 =2)
        for k in range(0,3): #(z+1 =3)
            if (i+j+k)!=n:
                l.append([i,j,k])
print(l)