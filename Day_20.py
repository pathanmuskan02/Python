# Oops
# class
class PFS71:
    python_trainer = "Nandini" # attribute
    def attend_class(self):
        print("attend the class")
    def exam(self):
        print("writing the exam")
    def mock_interviews(self):
        print("attending mock interview")
# object
student1 = PFS71()
print(student1.python_trainer)
student1.attend_class()
student1.exam()
student1.mock_interviews()

class employee:
    employee_name = "Muskan"
    employee_id = 1234
    def login(self):
        print("you are logged in successfully")
    def meeting(self):
        print("Get ready! the meeting is going to start")
    def salary(self):
        print("your salary is credited")
employee1 = employee()
print(employee1.employee_name)
print(employee1.employee_id)
employee1.login()
employee1.meeting()
employee1.salary()

#instance attribute
#class
class PFS71:
    #constructor
    def __init__(self,std_name,std_id,std_marks):
        self.std_name = std_name  #instance attribute
        self.std_id = std_id      #instance attribute
        self.std_marks = std_marks  #instance attribute
    def std_details(self):
        print(f"student name is {self.std_name}, id is {self.std_id} and marks are {self.std_marks}")
# object
student1 = PFS71("muskan",1234,80)
student2 = PFS71("Prasanna",5678,85)
student1.std_details()
student2.std_details()


class company:
    #constructor
    def __init__(self,employee_name,employee_id,employee_salary):
        self.employee_name = employee_name  #instance attribute
        self.employee_id = employee_id      #instance attribute
        self.employee_salary = employee_salary  #instance attribute
    def employee_details(self):
        print(f"employee name is {self.employee_name}, id is {self.employee_id} and salary is {self.employee_salary}")
# object
employee1 = company("muskan",1234,90000)
employee2 = company("Prasanna",5678,85000)
employee1.employee_details()
employee2.employee_details()


class PFS71:
    python_trainer = "Nandini" # attribute
    @classmethod
    def placements(instance):   # class method
        print("placements") 
    @staticmethod 
    def drive():   # static method - the drive is not related to cls, so we use static method
        print("conductuing drive") 
    def attend_class(self):
        print("attend the class")
    def exam(self):
        print("writing the exam")
    def mock_interviews(self):
        print("attending mock interview")
# object
student1 = PFS71()
print(student1.python_trainer)
student1.attend_class()
student1.exam()
student1.mock_interviews()
PFS71.placements()
PFS71.drive()


class PFS71:
    python_trainer = "Nandini" # attribute
    # @classmethod   if we are using @ we have to take instance or self anything in placements bracket like def placements(instance):
    def placements():   # class method
        print("placements") 
    # @staticmethod 
    def drive():   # static method - the drive is not related to cls, so we use static method
        print("conductuing drive")
    #constructor
    def __init__(self,std_name,std_id,std_marks):
        self.std_name = std_name  #instance attribute
        self.std_id = std_id      #instance attribute
        self.std_marks = std_marks  #instance attribute
    def std_details(self):
        print(f"student name is {self.std_name}, id is {self.std_id} and marks are {self.std_marks}")
# object
student1 = PFS71("muskan",1234,80)
student2 = PFS71("Prasanna",5678,85)
student1.std_details()
student2.std_details()

class ATM:
    balance = 100000  #class attribute
    def __init__(self,card_no,pin):
        self.card_no = card_no
        self.pin = pin
    def withdraw(self,amount):
        self.amount = amount
        #global balance
        if self.amount<ATM.balance:
            ATM.balance -= self.amount
        else:
            print("insufficient funds")
    def deposit(self,amount):
        self.amount = amount
        #global balance
        if self.amount<0:
            print("amount can't be negative")
        else:
            ATM.balance+=self.amount
    def balance_check(self):
        print(f"current balance in your account is {ATM.balance}")
user1 = ATM(12345,50000)
user1.withdraw(50000)
user1.balance_check()
user1.deposit(1000)
user1.balance_check()