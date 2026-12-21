# Exceptions
try:
    a = int(input())
    b = int(input())
    print(a/b)
except:   
#except ZerodivisionError as e ( if we don't know which error we get we can use like this) 
    #print(e)
    print("code has zero division error")
else:
    print("code doesn't have any error")
finally:
    print("code executed")

'''a = int(input())
b = int(input())
print(a/b) '''    # if we give 10 and 0 as input it will show zero division error  

# raise keyword
def div(x,y):
    if y==0:
        raise ZeroDivisionError()
    return x/y
# div(3,0)
# exception handling
try:
    div(10,0)  # error code
except:
    print("division with zero")


# custom exception
# if user want to create an exception, we call it as custom exception
class NegativeBalanceError(Exception):
    pass
def withdraw(amount):
    balance = 10000
    if amount < 0:
        raise NegativeBalanceError()
    balance = balance-amount
    return f'{amount} withdrawn, current balance is {balance}'
# withdraw(-500)
try:
    a = withdraw(500)
    print(a)
except:
    print('amount is negative')

# Invalid credentials
class InvalidCredentialsError(Exception):
    pass
def login(username, password):
    correct_username = "Muskan"
    correct_password = "12345"
    if username != correct_username or password != correct_password:
        raise InvalidCredentialsError()
    return f'{username} logged in successfully'
# login("Muskan", "123")
try:
    a = login("Muskan", "12345")
    print(a)
except:
    print('Invalid username or password')

class InvalidCredentialsError(Exception):
    pass
def login(username, password):
    usernames = ["Muskan", "Tharuny", "Prasanna", "Pavithra", "Sneha"]
    passwords = [12345, 23456, 34567, 45678, 12098]
    if username not in usernames:
        raise InvalidCredentialsError()
    index = usernames.index(username)
    if passwords[index] != password:
        raise InvalidCredentialsError()
    return f'{username} logged in successfully'
username = input("Enter username: ")
password = input("Enter password: ")
try:
    a = login(username, password)
    print(a)
except:
    print('Invalid username or password')