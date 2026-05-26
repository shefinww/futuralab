from hmac import new


# Press the green button in the gutter to run the script.
# if __name__ == '__main__':
#     print_hi('PyCharm')
#
# vegetables =("tomato","olive","jalopino","cucumber","lady finger")
# print(vegetables [2])
#
# str=["apple","banana","cherry","grape"]
# str.remove("banana")
# print(str)
# abc=["apple","banana","cherry",40,9]
# del abc[1:3]
# print(abc)
# thislist=["apple","banana","cherry"]
# thislist.clear()
# print(thislist)
# thislist=["1","2","3","4","5","6","7"]
# print(thislist)
# thislist.pop(2)
# print(thislist)
# x={"apple","banana","cherry"}
# y={"pineapple","mango","cherry"}
# y.update(y)
# print(x)

# y={"apple","banana","cherry"}
# x.add("orange")
# print(x)

# x={"apple","banana","cherry",10}
# x.remove("apple")
# print(x)

# abc={1,2,2,4,4,5}
# b=set(abc)
# abc=list(b)
# print(abc)

# set1={"apple","banana","olive")
# set2={"watermelon","orange","jackfruit"}
# set3=set1.union(set2)
# print(set3)

# x={"apple","kiwi","mango"}
# y={"apple","banana","cherry"}
# z=x.symmetric_difference(y)
# print(z)

# x={"apple","banana","mango"}
# y={"apple","kiwi","mango"}
# z=x.intersection(y)
# print(z)

# x={"appple","banana","kiwi","orange"}
# y={"berry","coco","mango","banana"}
# z=x.difference(y)
# print(z)

# students={"name":"xyz","mark":85,"place":"calicut"}
# print(students)

# students={"name":"xyz","mark":85,"place":"calicut"}
# for i in students.items():
#     print(i)

# students={"name":"xyz","mark":85,"place":"calicut"}
# for i in students.keys():
#     print(i)

# thisdict={"brand":"toyota","colour":"red","year":2012}
# thisdict={"price:22278rs"}
# print(thisdict)

# car=  {
#     "brand": "ford",
#     "color": "red",
#     "model": "4"
# }
# print(car)

# car=  {
#     "brand": "ford",
#    "color": "red",
#     "model": "4"
#  }
# print(car)
# car.popitem()
# print(car)

# def add():
#     a=10
#     b=20
#     c=30
#     d=(a+b+c)/3
#     print(d)
# add()

# def avg(n1, n2, n3):
#     sum=n1+n2+n3
#     average=sum/3
#     print(average)
# avg(234, 6789,456)

# def evens():
#     sum = 0
#     for i in range(10, 21, 2):
#         sum += i
#     print(sum)
# evens()

# def add(a,b):
#     c= a+b
#     print(c)
#     add(10,20)
#     add(50,10)
#     add(60,20)

# list=["1","2","3","4","5"]
# try:
#     print(list[7])
# except IndexError:
#       print("error")

# file=open(r'C:\Users\user\Desktop\demo.txt','r')
# data=file.read()
# print(data)
# file.close()

# file = open(r'C:\Users\user\Desktop\demo.txt','a')
# file.write("huyyy")
# file.close()

# try:
#
#      file=open(r'C:\Users\user\Desktop\de1o.txt','r')
#      data=file.read()
#      print(data)
#      file.close()
# except FileNotFoundError:
#      print("File  does not exist)


# file=open(r'C:\Users\user\Desktop\demo.txt','r')
# data=file.read()
# print(data)
# file.close()
# strin="hello world"
# count=len(strin.replace(" ",""))
# print(count)

#       class Student:
# #        def method1(self):
# #         print("method1")
# #
# #         obj=Student()
# #         obj.method1()
# #
# #         obj1=Student()
# #         obj1.method1()
#
#


# class Student:
#     def method1(self):
#         print("method1")
#
#         obj=Student()
#         obj.method1()
#         obj1=Student()
#         obj1.method1()


# class collage:
#     def __init__(self):
#         print(" collage")
#         def method1(self):
#          print("constructing method1")
#
# obj=collage()
# obj1=collage()





# class BankAccount:
#     def __init__(self, owner, balance=0):
#         self.owner = owner
#         self.balance = balance
#
#     def deposit(self, amount):
#         self.balance += amount
#         return self.balance
#
#     def withdraw(self, amount):
#         if self.balance >= amount:
#             self.balance -= amount
#             return amount
#         else:
#             return "Insufficient funds"
#
#
#
# account = BankAccount("Alice", 1000)
#
#
# account.deposit(500)
# print("Balance after deposit:", account.balance)
#
#
# print("Withdrawn:", account.withdraw(1200))
# print("Balance after withdrawal:", account.balance)
#
# print("Withdraw attempt:", account.withdraw(500))
# print("Final balance:", account.balance)

# class Vehicle:
#     def start(self):
#         print("Vehicle start")
#
# class Car(Vehicle):
#     def drive(self ):
#         print("car drive")
#
# obj=Car()
# obj.start()
# obj.drive()

# class Parent:
#     def input_name(self ):
#         self.name = input(" enter student name: ")
#
# class Student(Parent):
#     def input_mark1(self):
#         self.mark1 = float(input(" enter mark of subject 1: "))
#         self.mark2 = float(input(" enter mark of subject 2: "))
#
#     def calculate(self ):
#         self.total=self.mark1+self.mark2
#         self.average=self.total/2
#
#     def display(self):
#         print("Student Name:\n", self.name)
#         print("Total Mark:", self.total)
#         print("Average Mark:", self.average)
#
#
# obj=Student()
# obj.input_name()
# obj.input_mark1()
# obj.calculate()
# obj.display()

# class Employee:
#     def input_name(self):
#         self.name = input("Please enter your name: ")
#
# class Child(Employee):
#     def input_salary(self):
#         self. salary =int(input("Please enter your salary: "))
#         self.amount=int(input("Please enter your amount: "))
#
#     def calculate_salary(self): 0-+0
#         self.total_salary = (self.salary + self.amount)
#
#     def display(self):
#         print("Employee name:",self.name)
#         print("Total salary:",self.total_salary)
#
#
# obj=Child()
# obj.input_name()
# obj.input_salary()
# obj.calculate_salary()
# obj.display()

# class parrot:
#     def fly(self):
#         print('parrot can fly')
#         def swim(self):
#          print('parrot cant swim')
# class penguin:
#     def fly(self):
#         print('penguin cant fly')
#         def swim(self):
#             print('penguin can swim')
#
#     def test(obj):
#         obj.fly()
#         obj.swim()
#
# obj = parrot()
# test(obj)
# obj = penguin()
# test(obj)

# class college:
#     def department(self,dpt_name):
#         print("parent method",dpt_name)
#
# class student(college):
#     def department(self,dpt_name):
#         super().department("DS")
#         print("child method",dpt_name)
#
#
# obj=student()
# obj.department("CSS")



# list=[10,-2,5,-7,8,-1]
# negative=[i for i in list if i<0]
# print(negative)

# students={"name":"abc","mark":15}
# stud_details={i.upper(): i.title() for i,j in students.items()}
# print(stud_details)

# Create a list of numbers divisible by 2 from 1 to 20

# numbers=[4,6,7,9]
# a=[i for i in numbers if i%2==0]
# print(a)

# word=["hello world"]
# a=[i for i in word]
# print(a)
