# class BankAccount:
#     def __init__(self, balance):
#         self.__balance = balance 

#     def deposit(self, amount):
#         self.__balance += amount
#         print(f"Deposited: {amount}")

#     def withdraw(self, amount):
#         if amount <= self.__balance:
#             self.__balance -= amount
#         else:
#             print("Insufficient balance")

#     def show_balance(self):
#         print("Balance:", self.__balance)

# acc = BankAccount(1000)
# acc.deposit(500)
# acc.withdraw(300)
# acc.show_balance()


# class Student:
#     def __init__(self, name, marks):
#         self.__name = name
#         self.__marks = marks

#     def display(self):
#         print("Name:", self.__name)
#         print("Marks:", self.__marks)

# s = Student("Ali", 85)
# s.display()


# class Employee:
#     def __init__(self, salary):
#         self.__salary = salary

#     def update_salary(self, salary):
#         self.__salary = salary
#         print("Salary updated")

#     def display_salary(self):
#         print("Salary:", self.__salary)


# e = Employee(50000)
# e.update_salary(60000)
# e.display_salary()


# class Vehicle:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model

# class Car(Vehicle):
#     def display(self):
#         print("Brand:", self.brand)
#         print("Model:", self.model)

# c = Car("Toyota", "Corolla")
# c.display()


# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age


# class Student(Person):
#     def display(self):
#         print("Name:", self.name)
#         print("Age:", self.age)


# s = Student("Ahmed", 20)
# s.display()

# class Grandparent:
#     def show_grandparent(self):
#         print("I am Grandparent")

# class Parent(Grandparent):
#     def show_parent(self):
#         print("I am Parent")

# class Child(Parent):
#     def show_child(self):
#         print("I am Child")

# c = Child()
# c.show_grandparent()
# c.show_parent()
# c.show_child()

# class Device:
#     def __init__(self, brand):
#         self.brand = brand

# class Computer(Device):
#     def display(self):
#         print("Brand:", self.brand)
#         print("This is a Computer")
# class Laptop(Computer):
#     def display(self):
#         print("Brand:", self.brand)
#         print("This is a Laptop")

# l = Laptop("Mac")
# l.display()


# class Person:
#     def __init__(self, name):
#         self.name = name

# class Employee(Person):
#     def __init__(self,name, number):
#         super().__init__(name)
#         self.number = number

# class Manager(Employee):
#     def __init__(self,name, number):
#         super().__init__(name,number)

#     def display(self):
#         print("Manager Name:", self.name)
#         print("Employee ID:", self.number)

# m = Manager("Sara",999)
# m.display()

# class Academics:
#     def __init__(self, subject):
#         self.subject = subject

# class Sports:
#     def __init__(self, sport):
#         self.sport = sport

# class Student(Academics, Sports):
#     def __init__(self, subject, sport):
#         Academics.__init__(self, subject)
#         Sports.__init__(self, sport)

#     def display(self):
#         print("Subject:", self.subject)
#         print("Sport:", self.sport)

# s = Student("Math", "Cricket")
# s.display()

class Camera:
    def camera_feature(self):
        print("Camera Feature Enabled")

class MusicPlayer:
    def music_feature(self):
        print("Music Player Enabled")

class Smartphone(Camera, MusicPlayer):
    def display_features(self):
        self.camera_feature()
        self.music_feature()

phone = Smartphone()
phone.display_features()