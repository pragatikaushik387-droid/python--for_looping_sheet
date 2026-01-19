----------------------------------------------------- for loop-------------------------------------

 1. Write a program to print numbers from 1 to 100.
for i in range (1,101):
    print(i)



2. Write a program to print all even numbers between 1 and 50. 
for i in range(1,51):
    if((i%2)==0):
        print(i)


3. Write a program to print the sum of first n natural numbers. 
n = int(input("Enter number:"))
val = 0
for i in range(1,n+1):
    val = val + i
print("sum is :" ,val) 
    


4. Write a program to print the multiplication table of a given number.
n = int(input("Enter number:"))
for i in range (1, 11):
    print(n, "x",i,"=",n*i)



5. Write a program to print all elements of a list using a for loop.

my_list = [10, 20, 30, 40, 50]

for i in my_list:
    print(i)




6.  Write a program to count the number of vowels in a string.

s = input("Enter a string: ")
count = 0

for ch in s:
    if ch in "aeiouAEIOU":
        count += 1

print("Number of vowels:", count)





7. Write a program to find the largest number in a list.  

numbers = [12, 45, 7, 89, 23]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest number:", largest)











8. Write a program to print all prime numbers between 1 and 100.  

num = int(input("Enter the number:"))
count = 0
a = 1
while (a<= num):
    if (num % a)== 0:
        count = count + 1
    a = a+1
if count == 2:
    print("prime")
else:
    print("Not prime")





9. Write a program to calculate the factorial of a number using a for loop. 

n = int(input("enter number:"))
f = 1
for i in range(1,n+1):
    f = f*i
print(f)





10.  Write a program to print the reverse of a string using a for loop.

s = input("Enter a string: ")
rev = ""

for ch in s:
    rev = ch + rev

print("Reversed string:", rev)




------------------------------------------------------------------while loop-----------------------------------------------

11.  Write a program to print numbers from 1 to 50 using a while loop. 

a = 1
while a<= 50:
    print(a)
    a = a+1




12.  Write a program to print all odd numbers between 1 and 50.

a = 1
while a<=50:
    if (a%2 != 0):
        print(a)
    a = a+1




13. Write a program to calculate the sum of digits of a number. 

num = int(input("Enter the number:"))
add = 0
a = 1
while a<= num:
    rem = num % 10
    add = add + rem
    num = num // 10
print(add)





14.  Write a program to reverse a number using a while loop. 

num = int(input("Enter the number:"))
add = 0
a = 1
while a<= num:
    rem = num % 10
    add = add*10 + rem
    num = num // 10
print(add)



    
15.  Write a program to find the factorial of a number using a while loop. 

n = int(input("Enter number: "))
fact = 1
i = 1
while i <= n:
    fact = fact * i
    i = i + 1
print("Factorial =", fact)





16. Write a program to keep taking input from the user until the user enters 0. 

n = int(input("Enter number:"))
while n != 0:
    n = int(input("Enter input:"))
    


17.  Write a program to find the largest digit in a number. 

n = int(input("Enter number:"))
max_dig = 0
while n > 0:
    digit = n % 10
    if (max_dig < digit):
        max_dig = digit
    n = n//10
print(max_dig)




18.  Write a program to check whether a number is a palindrome. 

num = int(input("Enter number:"))
copy = num
add = 0
a = 1
while a<= num:
    rem = num%10 
    add = add*10 + rem
    num = num // 10
print("Reverse number:",add)
if copy == add:
    print("Palindrome")
else:
    print("Not Palindrome")






19.  Write a program to print the Fibonacci series up to n terms.
n = int(input("enter number:"))
a = 0
b = 1
print(a)
print(b)
for i in range(1,n):
    c = a+b
    print(c)
    a = b
    b = c






20. Write a program to implement a number guessing game using a while loop.

import random

num = random.randint(1,6)

while True:
    ch = int(input("Guess the number please:"))
    if ch == num:
        print("You Win")
    else:
        print("Try Again Please!")



----------------------------------------------------------------------MIXED (FOR + WHILE)--------------------------------------------------------------



21.  Write a program to print a number pattern using loops.

for i in range(1,6):
    for j in range(1,i+1):
        print(i,end = " ")
    print()





22. Write a program to count the frequency of each character in a string.

s = input("Enter a string: ")

for ch in s:
    count = 0
    for c in s:
        if c == ch:
            count += 1
    print(ch, ":", count)





23. . Write a program to print all Armstrong numbers between 1 and 1000.

for i in range(1,1001):
    sum = 0
    n = i

    while n > 0:
        digit = n%10
        sum = sum + digit ** 3
        n = n//10

    if sum == i:
        print(i)
        





24. Write a program to simulate an ATM menu using a while loop.   


balance = 15000
print("ATM MENU")
print("1. Check Balance")
print("2. Deposit Balance")
print("3. Withdraw")
print("4. Exit")

choice = int(input("Enter your Choice Please:"))


if (choice == 1):
    print("Your Current Balance is :",balance)

elif(choice == 2):
    dep_amt = int(input("Enter your deposit amount:"))
    bal = balance + dep_amt
    print("Total amount is:",bal)
    
elif (choice == 3):
    with_d = int(input("Enter your withdraw amt:"))
    with_amt = balance - with_d
    print("Current balance is :",with_amt)

elif (choice == 4):
    print("Bye_Bye")







25.  Write a program to find the GCD of two numbers using loops.    

n1 = int(input("Enter number A: "))
n2 = int(input("Enter number B: "))

hcf = 1
for i in range(1,n1+1):
    if (n1 % i == 0 and n2 % i == 0):
        hcf = i
print("hcf is :",hcf)"""
































