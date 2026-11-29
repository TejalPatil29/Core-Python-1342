class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Marks:", self.marks)


s1 = Student("Neha", 21, 87)
s2 = Student("Ravi", 22, 98)
s3 = Student("Shyam", 23, 67)

s1.display()
s2.display()
s3.display()



class bankaccount:
    def __init__(self,name,balance):
       self.name = name
       self.balance = balance

    def deposit(self,amount):
        self.balance = self.balance + amount
        print("deposit amount:", amount)  

    def withdraw(self,amount):
        if amount <=self.balance:
            self.balance = self.balance - amount
            print ("withdraw amount:",amount)
        else:
            print ("Insufficient balance") 

    def display_balance(self):
        print("Account holder:",self.name)
        print("Available Balance:",self.balance)
        
b1 = bankaccount("Sejal", 10000)

b1.display_balance()
b1.deposit(5000)
b1.display_balance()
b1.withdraw(2000)
b1.display_balance()                       




class Employee:
    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary

    def display_employee(self):
        print("Employee Name:", self.name)
        print("Employee ID:", self.employee_id)
        print("Salary:", self.salary)


class Manager(Employee):
    def __init__(self, name, employee_id, salary, department):
        super().__init__(name, employee_id, salary)
        self.department = department

    def display_manager(self):
        self.display_employee()
        print("Department:", self.department)


m1 = Manager("Tejal", 101, 30000, "IT")
m1.display_manager()



class CreditCard:
    def payment(self):
        print("Payment done using Credit Card")

class UPI:
    def payment(self):
        print("Payment done using UPI")

class NetBanking:
    def payment(self):
        print("Payment done using Net Banking")

c = CreditCard()
u = UPI()
n = NetBanking()

c.payment()
u.payment()
n.payment()



class Vehicle:
    def start(self):
        print("Vehicle is starting")

class Car(Vehicle):
    def start(self):
        print("Car is starting")

class Bike(Vehicle):
    def start(self):
        print("Bike is starting")

class Bus(Vehicle):
    def start(self):
        print("Bus is starting")

c = Car()
b = Bike()
bus = Bus()

c.start()
b.start()
bus.start()



from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_area(self):
        print("Rectangle Area:", self.length * self.width)

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        print("Circle Area:", 3.14 * self.radius * self.radius)

r = Rectangle(10, 5)
c = Circle(7)

r.calculate_area()
c.calculate_area()




class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_person(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Doctor(Person):
    def __init__(self, name, age, specialization):
        super().__init__(name, age)
        self.specialization = specialization

    def display_doctor(self):
        self.display_person()
        print("Specialization:", self.specialization)


class Surgeon(Doctor):
    def __init__(self, name, age, specialization, experience):
        super().__init__(name, age, specialization)
        self.experience = experience

    def display_surgeon(self):
        self.display_doctor()
        print("Operation Experience:", self.experience, "years")


s = Surgeon("Rahul", 35, "Heart Surgeon", 10)

s.display_surgeon()




class Employee:
    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary
            print("Salary updated successfully")
        else:
            print("Invalid salary")


class Developer(Employee):
    def __init__(self, name, employee_id, salary, language):
        super().__init__(name, employee_id, salary)
        self.language = language

    def display_developer(self):
        print("Name:", self.name)
        print("Employee ID:", self.employee_id)
        print("Programming Language:", self.language)
        print("Salary:", self.get_salary())


d = Developer("Tejal", 101, 30000, "Python")

d.display_developer()

print()

d.set_salary(40000)

print("Updated Salary:", d.get_salary())




from abc import ABC, abstractmethod

class FoodOrder(ABC):
    def __init__(self, quantity, price):
        self.__quantity = quantity
        self.price = price

    def get_quantity(self):
        return self.__quantity

    def set_quantity(self, quantity):
        if quantity > 0:
            self.__quantity = quantity
        else:
            print("Invalid quantity")

    @abstractmethod
    def calculate_bill(self):
        pass


class PizzaOrder(FoodOrder):
    def calculate_bill(self):
        bill = self.get_quantity() * self.price
        print("Pizza Bill:", bill)


class BurgerOrder(FoodOrder):
    def calculate_bill(self):
        bill = self.get_quantity() * self.price
        print("Burger Bill:", bill)


p = PizzaOrder(2, 200)
b = BurgerOrder(3, 100)

p.calculate_bill()
b.calculate_bill()