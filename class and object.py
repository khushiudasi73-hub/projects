class Student:
  name='karan'
#creating object instance
s1=Student()
print(s1.name)
#create a class car and make a function start() that prints 'car started'
class Car:
  def __init__(self):
    print('car started')
s7= Car()
#oop in python -> object oriented programming
#class- blueprint/group of object/blueprint for creating object
# FOR EXAMPLE
#creating class
class student:
  name='khushi'
#every class must have a particular object
# creating object (instance)
s1=student()
print(s1.name)
#constructor- __init__ function executes at the time of object created . ALL CLASSES HAVE THIS WHICH IS ALWAYS EXECUTED WHEN THE object IS BEING INITIATED
# always includes parameter basic is self   
#for example
#create a class mobile with a function that prints mobile brand
class mobile:
  def __init__(self):
    print('realme')
s1=mobile()
#default constructor
class h: 
  def __init__(self):
    pass
#parameterized constructor
class stu:
  def __init__(self, name, marks):
    self.name=name
    self.marks=marks
    print('adding new student in database')
s3=stu('khushi',98)
print(s3.name, s3.marks)
#atrribute-> variable/data that stores
#class.attr (class attribute) - 1 time
# obj.attr(different object have diff instances)-different like(self.name)
class r:
  clg='davv'
  name='khushi'
  def __init__(self,name):
    self.name=name #object attr > class attr
s1=r('khwahish')
print(s1.name)
#create a class student1 with variables name and age using parameterized constructor print both values using object
class student1:
  def __init__(self,name,age):
    self.name=name
    self.age=age
a=student1('tom',17)
print(a.name)
print(a.age)
#create a class car1 with variable brand and price create two objects with different values
class car1:
  def __init__(self,brand,price):
    self.brand=brand
    self.price=price
k=car1('bmw',100000)
print(k.brand,k.price)
k1=car1('audi',90000)
print(k1.brand,k1.price) 
#METHODS -> METHODS ARE FUNCTION THAT BELONG TO OBJECT
class student1:
  def __init__(self,name,age):
    self.name=name
    self.age=age
  def welcome(self):
    print('welcome student',self.name)
  def get_age(self):
    print(f'your age is {self.age}')
h=student1('khushi',17)
print(h.name,h.age)
h.welcome()
h.get_age()
#create students class that takes name and marks of 3 subjects as arguments in constructor 
# then create a method to print the average
class students:
  def __init__(self,name,marks):
    self.name=name
    self.marks=marks
  def average(self):
    sum=0
    for val in self.marks:
      sum+=val
    print(f'hiee {self.name} your avg score is {sum/3}')
k9=students('tony stark',[98,90,97])       
k9.average()
k9.name='khushi'
k9.average()
#GAMING QUESTION
class gamer:
  def __init__(self,username,level):
    self.username=username
    self.level=level
  def level_up(self):
    self.level+=1
  def show(self):
    print(f'{self.username} is at level {self.level}')
a=gamer('admin',6)
a.level_up()
a.level_up()
a.show()
#voting system
class vote:
  def __init__(self,name,age):
    self.name=name
    self.age=age
  def can_vote(self):
    if self.age>=18:
      print('Eligible')
    else:
      print('not eligible')
d=vote('harsh',19)
d.can_vote()
a=vote('khushi',17)
a.can_vote()
#shopping
class Shopping_cart:
  def __init__(self,total):
    self.total=total
  def add_item(self,price):
    self.price=price
    self.total+=self.price
    print(f'the total amount is {self.total}')
n=Shopping_cart(0)
n.add_item(1500)
n.add_item(45)
#REMOTE VOLUME CLASS
class Volume:
  def __init__(self,volume):
    self.volume=volume
  def increase(self):
    self.volume+=1
  def decrease(self):
    self.volume-=1
  def show(self):
    print (f'your current volume is : {self.volume}')
m=Volume(78)
m.increase()
m.increase()
m.decrease()
m.show()
#USERNAME CHECKER
class username:
  def __init__(self,username):
    self.username=username
  def check(self):
    if len(self.username)>=5:
      print('valid username : ',self.username)
    else:
      print('Too short',self.username)
u=username('admin')
u.check()
#CREATE A CLASS MOVIE WITH VARIABLES NAME AND RATING PRINT WHETHER THE MOVIE IS HIT OR FLOP BASED ON THEIR RATING
class movie():
  def __init__(self,name,ratings):
    self.name=name
    self.ratings=ratings
  def give(self):
    self.ratings+=1
  def less_rating(self):
    self.ratings-=1    
  def rate(self):
    if self.ratings>=5:
      print(f'{self.name} is very hit movie')
    else:
      print(f'{self.name} is very flop movie') 
k=movie('ddlj',3)
k.give()
k.give()
k.give()
k.less_rating() 
k.rate()
#create a class num with variables even and odd also add a loop with range (1,10) and create two methods if the number is even than do addition and on other method do multiply        
class num:
  def __init__(self,even,odd):
    self.even=even
    self.odd=odd
  def add_of_even(self):
    for i in range(1,11):
      if i%2==0:
        self.even+=i
    print(f'the sum of even numbers is : {self.even}')
  def multiply_of_odd(self):
    for k in range(1,11):
      if k%2!=0:
        self.odd*=k
    print(f'the multiply of odd numbers is {self.odd}')
h=num(0,1)
h.add_of_even()
h.multiply_of_odd()
#BANK ACCOUNT
class bankaccount:
  def __init__(self,name,balance):
    self.name=name
    self.balance=balance
  def deposit(self,amt):
    self.balance+=amt
    print(f'THANKS {self.name}, {amt} is added to your acc your current balance is {self.balance}')
  def withdraw(self,amt1):
    if amt1>self.balance:
      print('insufficient balance', self.name)
    else:
      self.balance-=amt1
      print(f'WITHDRAW SUCCESSFUL {self.name} !! your current balance is {self.balance} ')
  def display_balance(self):
    print(f'DEAR {self.name} YOUR CURRENT BALANCE IS {self.balance}')
p=bankaccount('KHWAHISH',56000)
p.deposit(10000)
p.withdraw(700)
p.display_balance()





      
            






            





     