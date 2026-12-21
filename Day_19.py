# File handling
#Operations
# 1.Open()
# 2.Read()
# 3.Write()
# 4.Close()

file = open("students.txt","w")
file.write("Hi students")

file = open("students.txt","r")
data = file.read()
print(data)

# again we are writing the data which means,previous data wiil be override/erase and new data will be added
file = open("students.txt","w")
file_data = '''hello students, how are you?'''   
file.write(file_data)   # The previous data Hi students will be deleted because we are again writting 
                          # hello students, how are you? ... this will be printed

file = open("students.txt","r")
data = file.read()
print(data)

# to prevent data loss we need to open file in append mode - 'a'
file = open("students.txt","a")
new_data = "welcome to python programming"
file.write(new_data)
file = open("students.txt","r")  # previous data will not be deleted the new data will be added to previous data
print(file.read())

#reading the data from the file
file = open("students.txt","r")
print(file.read())
file.close()

file = open("students.txt","a")
new_data = '''\n I can do
I will definitely achieve this
I am the best'''
file.write(new_data)
file.close()

file = open("students.txt","r")
data = file.read()
print(data)
file.close

file = open("students.txt","r")
data = file.read(10)
print(data)
file.close

file = open("students.txt","r")
print(file.readline()) # if we know how many lines to read we cam use this line for that times we need to read
# if we don't know how many lines to read or multiple lines we can use this
for line in file:
    print(line)

file = open("students.txt","r")
print(file.readlines())

with open("students.txt","r") as file:  # if we writting using with the file will automatically close after operation we no need to use close
    for line in file:
        print(line)

# Store all prime numbers from 2 - 1000
primes = []
for i in range(2, 1001):
    for j in range(2, i):
        if i % j == 0:
            break 
    else:
        primes.append(i)
print(primes)

file = open("primes.txt", "w")
for i in primes:
    file.write(str(i) + "\n")
file.close()

# Shopping bill generator - product_name, quantity, price --> Calculate individual product cost, Calculate total bill
d = {}
total = 0
for i in range(3):
    product_name = input("Enter Product Name: ")
    quantity = int(input("Enter Quantity: "))
    price = float(input("Enter Price: "))
    d[product_name] = [quantity, price]
    product_cost = quantity * price
    print(product_cost)
    total += product_cost
print("Total:", total)