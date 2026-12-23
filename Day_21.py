class calculator:

    # instance attribute
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def addition(self):
        return self.x + self.y
    def subtraction(self):
        return abs(self.x - self.y)
    def multiplication(self):
        return self.x * self.y
    def division(self):
        if self.y==0:
            print("division with zero is not possible")
        else:
            return self.x/self.y
c = calculator(5,6)
print(c.x,c.y)
a = c.addition()
print("addition is ",a)
s = c.subtraction()
print("subtraction is ",s)
m = c.multiplication()
print("multiplication is ",m)
d = c.division()
print("division is ",d)


# class attribute
class calculator:
    x = int(input("Enter first number: "))
    y = int(input("Enter second number: "))
    # class attributes
    def addition():
        return calculator.x + calculator.y
    def subtraction():
        return abs(calculator.x - calculator.y)
    def multiplication():
        return calculator.x * calculator.y
    def division():
        if calculator.y == 0:
            print("division with zero is not possible")
        else:
            return calculator.x / calculator.y
c = calculator
print(c.x, c.y)
a = c.addition()
print("addition is", a)
s = c.subtraction()
print("subtraction is", s)
m = c.multiplication()
print("multiplication is", m)
d = c.division()
print("division is", d)

# global attributes (global variables)
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
class calculator:
    def addition():
        return x + y
    def subtraction():
        return abs(x - y)
    def multiplication():
        return x * y
    def division():
        if y == 0:
            print("division with zero is not possible")
        else:
            return x / y
c = calculator
print(x, y)
a = c.addition()
print("addition is", a)
s = c.subtraction()
print("subtraction is", s)
m = c.multiplication()
print("multiplication is", m)
d = c.division()
print("division is", d)

# Encapsulation
# public - self.x (x is attribute)  # we can modify and can access out of class
# protect - self._x     # we can modify and can access out of class
# private - self.__x     # we cannot modify and cannot access out of class to access we need to use method name 
class Employee:
    def __init__(self,name,ID,salary,project):
        self.name = name
        self.ID = ID
        self._project = project
        self.__salary = salary
    def emp_details(self):
        print(f"employee name is {self.name}, id is {self.ID} and working on {self._project}")
    def emp_salary(self):
        return self.__salary
employee1 = Employee("Muskan",123,50000,"VisualDSA")
print(employee1.name)
print(employee1.ID)
print(employee1._project)
#print(employee1.__salary)
# we cannot access salary here because it is private attribute,to acesse we need to use method name
print(employee1.emp_salary())

class Employee:
    def __init__(self,name,ID,salary,project):
        self.name = name
        self.ID = ID
        self._project = project
        self.__salary = salary
    def emp_details(self):
        print(f"employee name is {self.name}, id is {self.ID} and working on {self._project}")
    def emp_salary(self):
        return self.__salary
employee1 = Employee("Muskan",123,50000,"VisualDSA")
print(employee1.name)
employee1.name = "Prasanna" # we can modify muskan with prasanna
print(employee1.name)
#print(employee1.ID)
#print(employee1._project)
employee1.__salary = 20000
print(employee1.emp_salary())