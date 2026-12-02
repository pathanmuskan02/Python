# A user tries to withdraw money from ATM .If withdraw amount is less than balance then print don't allow otherwisw allow
withdraw_amount = int(input("Enter the withdraw amount: "))
balance = 50000
if withdraw_amount < balance:
    balance = balance-withdraw_amount
    print(f'{withdraw_amount} withdrew')
    print(f'balance in your account {balance}')
else:
    print('sorry for inconvenience, Insuffecient balance in your account')

# if we want specific amount using nested if
withdraw_amount = int(input("Enter the withdraw amount: "))
balance = 50000
if (withdraw_amount%100 == 0) or (withdraw_amount %200 == 0) or (withdraw_amount %300 == 0) :
    if withdraw_amount < balance:
        balance = balance-withdraw_amount
        print(f'{withdraw_amount} withdrew')
        print(f'balance in your account {balance}')
    else:
        print('sorry for inconvenience, Insuffecient balance in your account')
else:
    print('please enter correct amount')

# Discount Calculation
 # 20% discount for 4500 is 4500 * 20/100 = 900
 # 
bill = float(input("enter the bill:"))
discount = 0
if bill>=2000:
    discount = bill*0.2
    amount_to_pay = bill-discount
    print(f'please pay {amount_to_pay}')
else:
    print("you are not eligible for discount")
    print(f'please pay {bill}')

# system check len of password .If len is 8 or more,password accepted otherwise print result
password = input("enter the password:")
# print(len(password))
if len(password)>=8:
    print("password Accepted")
else:
    print("password rejected , please select the password more than 8 characters")

# convert time 24hrs to 12hrs timing and add AM and PM
hours = int(input("hour:"))
minutes = int(input("minutes:"))
if hours<=12:
    print(f'time is {hours}:{minutes}')
else:
    hours = hours%2
    print(f'time is {hours}:{minutes}')

# Check whether the number id positive even oor positive odd
num = int(input("Enter a number: "))
if num > 0 and num % 2 == 0:
    print("Positive even number")
elif num > 0 and num % 2 != 0:
    print("Positive odd number")
else:
    print("Number is not positive")

# using nested if
num = int(input("Enter a number: "))
if num >= 0:
    if num % 2 == 0:
        print("Positive even number")
    else:
        print("Positive odd number")
else:
    if num % 2 == 0:
        print("Negative even number")
    else:
        print("Negative odd number")