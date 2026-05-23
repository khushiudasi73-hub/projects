print('khushi')
#find the largest number in a digit
u=76375436
max=0
while u>0:
    s=u%10
    if s>max:
        max=s
    u=u//10
print(f'the largest digit is {max}')
#take a number and print "reverse,sum of digits,largest,count of digits greater than 5                                        
a=int(input('enter your number:'))
temp=a
rev=0
sum=0
lar=0
count=0
while a>0:
    digit=a%10
    rev=rev*10+digit
    sum=sum+digit
    if digit>lar:
        lar=digit
    if digit>5:
        count+=1
    a=a//10
print(f'the sum of digits is:{sum}')
print(f'the largest number is: {lar}')
print(f'the number which is greater than 5 is:{count}')
if rev==temp:
    print(f'the number is palindrome : {rev}')
else:
    print(f'the number is not palindrome : the {temp} is not {rev}')
#MOVIE TICKET BOOKING SYSTEM
movie=input('enter movie name')
total_seat=50
while total_seat>0:
    booked_seat=int(input('enter tickets to purchase'))
    total_seat= total_seat-booked_seat
    if booked_seat<=total_seat:
        print('booking successful')
        print(f'the remaining seats available is : {total_seat}')
    else:
        print('not enough seats')
#RESTAURANT ORDER MANAGEMENT SYSTEM
menu={'pizza':250,'burger':120,'pasta':180,'cold drink':60}
total_bill=0
item_total=0
price=0
quantity=0
total_bill=0
while True:
    print('------------------WELCOME TO KHUSHI RESTAURANT--------------------')
    print('1.Show Menu')
    print('2.Ask item name')
    print('3.Calculate')
    print('4.Exit')
    ch=int(input('enter your choice : '))
    if ch==1:
        print(menu)
    elif ch==2:
        item=input('enter your item : ')
        if item in menu:
            price=menu[item]
            quantity=int(input('enter your quantity'))
            more=input('Do you want to order more darling (yes/no) ?')
            if more=='yes':
                print(menu)
                item=input('enter your item :')
                if item in menu:
                    price=menu[item]
                    quantity=int(input('enter your quantity :'))
            else:
                print('OKAY ! ENJOY YOUR MEAL SIR/MAM')
        else:
            print('SORRY! This item does not exist in our restaurant') 
    elif ch==3:
        item_total= price*quantity
        total_bill+=item_total
        print(f'YOUR TOTAL BILL IS : {total_bill}')
    elif ch==4:
        print('BYE BYE ! COME AGAIN')
        break 
    
                          











    
    









