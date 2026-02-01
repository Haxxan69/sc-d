#class car:
#    model = '1955'
#    color= 'red'
#obj1 = car()
#obj2 = car()
#print(f'obj1.color - {obj1.color}  model - {obj2.model}')
#print(obj2.color)


# class Rectangle:
#    def __init__(self,length,width):
#        self.length = length
#        self.width = width
#    def calculate_Area(self):
#        return self.length * self.width
#    def calculate_parameter(self):
#        return 2 * (self.length + self.width)
    
# rec1 = Rectangle(2,2)
# print('Area = ',rec1.calculate_Area())
# print('Parameter = ', rec1.calculate_parameter())

#class Student:
#    def __init__(self,name,marks):
#        self.name = name
#        self.marks = marks

#    def calculate_average(self):
#        avg = 0
#        for i in range(len(self.marks)):
#            avg += self.marks[i]
        # return avg/len(self.marks)
    
#     def result(self):
#         per = sum(self.marks)/len(self.marks) * 100
#         if(per > 50):
#             return 'PASSSSS ❤️'
#         return 'FAIl 😜'
    
#     def print_result(self):
#         print('Student : ',self.name)
#         for i in range(3):
#             print(f'Subject {i + 1 }',self.marks[i])
#         print('Average : ',self.calculate_average())
#         print(self.result())
# marksstu= [66,48,50]   
# stu1 = Student('Ninga',marksstu)
# stu1.print_result()

# class Account:
#     def __init__(self,acc_num,acc_bal):
#         self.acc_num = acc_num
#         self.acc_bal = acc_bal
    
#     def deposit(self,cash):
#         if (self.acc_num == 12233):
#            self.acc_bal = self.acc_bal +  cash
#         else:
#             print('No Account found')
    
#     def Withdarwl(self,cash):
#         if(self.acc_num == 12233):
#             if(self.acc_bal >= cash):
#                self.acc_bal = self.acc_bal - cash
#             else:
#                 print('Minimum balance')
#         return 'No Account found'
#     def check_Bal(self):
#         print('Account Balance -- > ',self.acc_bal)

# acc = Account(12233,1000)
# acc.deposit(100)
# acc.Withdarwl(500)
# acc.check_Bal()

# class Employee:
#     def __init__(self,id,name,salary):
#         self.id =id
#         self.name = name
#         self.salary =salary
    
#     def display(self):
#         anual_sal= self.salary * 12
#         print(f'Name -- {self.name}\nid --{self.id}\nAnual Salary -- {anual_sal}')

# ep = Employee('223344','Sir Ijaz',100000)
# ep.display()

