# inheritance
# Single inheritance
class company:
    company_name = "codegnan"
    def Rules(self):
        print("work under the company")
class Employee(company):
    def work(self):
        print("employee work")
employee1 = Employee()
employee1.work()
employee1.Rules()

# Multiple inheritance
class Employee1:
    def frontend(self):
        print("employee1 is working on frontend project")
class Employee2:
    def Backend(self):
        print("Employee2 is working on python project")
class FinalProject(Employee1,Employee2):
    def Production(self):
        print("Production successfully done")
P = FinalProject()
P.frontend()
P.Backend()
P.Production()

# Multi level inheritance
class CEO:
    def Idea(self):
        print("Idea for work")
class Manager(CEO):
    def Assigning_task(self):
        print("work implementation")
class Employee(Manager):
    def work(self):
        print("Doing the task")
e1 = Employee()
e1.Idea()
e1.Assigning_task()
e1.work()

# Hierarchal inheritance
class company:    # single parent class (single parent multiple children)
    def Rules(self):
        print("follow the company rules")
class HR(company):   # child 1
    def Hiring(self):
        print("Hiring the Employees")
class Development(company):   # child 2
    def building_websites(self):
        print("developing the websites")
class Sales(company):   # chlid 3
    def sales(self):
        print("doing sales for the company")
hr = HR()
dev = Development()
sale = Sales()
hr.Rules()
hr.Hiring()
print()
dev.building_websites()
dev.Rules()
print()

# Hybrid inheritnce - combination of any 2 inheritance
class Student():
    def reading(self):
        print("student is reading")
class Employee():
    def employee1(self):
        print("Employee is working on a project")
class Working_Student(Student,Employee):
    def assigned_Work(self):
        print("doing the assigned work")
class Internship(Working_Student):
    def intern(self):
        print("Intership time period is 6 months")
class Full_time(Internship):
    def Full_time_employee(self):
        print("Full time work")
object = Full_time()
object.reading()
object.employee1()
object.assigned_Work()
object.intern()
object.Full_time_employee()

# using constructor in single inheritance
class Company:
    # constructor
    def __init__(self, name, location):
        self.name = name
        self.location = location
    def company_details(self):
        print(f"Company Name is {self.name} and it's location is {self.location}")
    def rules(self):
        print("Work under the company")
class Employee(Company):
    def work(self):
        print("Employee work")
obj = Employee("Codegnan", "Hyderabad")
obj.work()
obj.rules()
obj.company_details()

# Bank application
'''class Bank_Account:
    balance = 50000
    def Account_holder_name(self):
        print("Account holder")
    def Account_number(self):
        print("This is account number")
    def IFSC_code(self):
        print("This is IFSC code")
class ATM(Bank_Account):
    def __init__(self, Account_holder_name, Account_number, IFSC_code, pin):
        self.Account_holder_name = Account_holder_name
        self.Account_number = Account_number
        self.IFSC_code = IFSC_code
        self.pin = pin
    def details(self):
        print(f"Account holder name is {self.Account_holder_name}, account number is {self.Account_number}, IFSC code is {self.IFSC_code} and pin is {self.pin}")
    def withdraw(self, amount):
        self.amount = amount
        if self.amount < ATM.balance:
            ATM.balance -= self.amount
        else:
            print("Insufficient Funds")
    def deposit(self, amount):
        self.amount = amount
        if self.amount < 0:
            print("Amount can't be Negative")
        else:
            ATM.balance += self.amount
    def balance_check(self):
        print(f"Current balance in your account is {ATM.balance}")

obj = ATM("Muskan", 123456789012, "UBC01234", 1234)
obj.details()
obj.withdraw(5000)
obj.deposit(3000)
obj.balance_check()'''