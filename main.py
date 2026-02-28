# THIS IS THE FIRST PROGRAM BY DAKSH
"""
THIS IS A DOC STRING WHICH CAN BE USED AS MULTILINE COMMENT
THERE IS NO MULTILINE COMMENTING IN PYTHON
"""

"""intro"""
# print("NAMASTE , WE ARE LEARNING PYTHON ! ")
# b="harsh"
# yo_kaso=15
# print(yo_kaso)


"""NUMBERS"""
# a=12
# c=45.6
# d=4/2
# e=34j
# print(type(a))
# print(type(c))
# print(type(d))
# print(type(e))

"""STRINGS"""
# st = "hello =027082479#%$#^&"
# print(type(st))

"""BOOLEAN"""
# T and F must be capital
# b=True
# c=False
# print(type(b))
# print(type(c))

"""UNICODE TO CHAR AND CHAR TO UNICODE"""
"""chr() converts unicode to char and ord() converts character to unicode"""
# b=65
# print(chr(b))
# print(ord("A"))

"""STRING SLICING"""
# string = "hello world"
# print(string[6: :1])

"""TYPE CONVERSION"""
# a=100
# print(type(a))
# a=float(a)
# print(type(a))

# convert string to int
# b="12"
# print(type(b))
# b=int(b)
# print(type(b))

"""bool"""
# falsy false and 0 and 0.0 and empty string or tuple or dictionary rest all truthy values
# a=12
# a=bool(a)
# print(type(a))
# print(a)


"""OUTPUT"""
# a="hello"
# b="world"
# c="4"

# # formated string 
# print("my name is",a,"and my age is",c)
# print(f"hello my name is {a} and my age is {c}")

"""INPUT"""
# # default input is string
# a=int(input("hello what is your age : "))
# print(type(a))
# print(f"your enetered age is {a}")

"""OPERATORS"""
# a=10
# b=20

# print(a+b)
# print(a-b)
# print(a*b)
# print(b/a)

# c=20
# d=3

# print(c/d)
# print(c//d)
# print(c%d)

# e=2
# f=4
# print(e**f)

"""ASSIGNMENT OPERATOR"""
# a=20

"""COMPOUND ASSIGNMENT OPERATIONS"""
# a=20
# print(a)
# a=a+20
# print(a)
# a+=20
# print(a)


"""COMPARISON OPERATOR"""
# print(20==30)
# print(20!=30)
# print(20>=30)
# print(20<=30)
# # strings will be compared based on the ascii value

# print(ord("A"))
# print(ord("B"))

# print("A" > "B")

"""LOGICAL OPERATORS"""
# print( (125>50) and (100==100) )

# print( 12!=12  or 23==25 or 10>9 )

# print( not(10>15) )

"""CONDITIONAL STATEMENTS"""
"""if else statements"""

# num = 30

# if num>10 :
#     print("the number is greater than 10")
# else :
#     print("the number is less than 10")

"""elif"""
# num=11
# if num<=10:
#     print("normal ice cream")
# elif num<=20:
#     print("a good ice cream")
# else:
#     print("cone")


"""QUESTIONS"""
"""take 2 input and print greatest between them"""
# a=float(input("Enter the first number :"))
# b=float(input("Enter the second number :"))

# if a>b:
#     print(f"First number {a} is greater than {b} the second number")
# elif a<b:
#     print(f"the Second number {b} is greater than the first number {a}")
# else :
#     print(f"both numbers a:{a} and b:{b} are equal")

"""get the gender and print the appropriate message"""
# a=input("Enter 'M' for male and 'F' for female :")

# if a=='M':
#     print("HELLO SIR")
# elif a=='F':
#     print("HELLO MA'AM")
# else:
#     print("ERROR")

"""Accept an integer and check if even or odd"""
# a=int(input("Enter an integer to check if even or odd"))

# if a%2 == 0:
#     print(f"the number {a} is even")
# else:
#     print(f"the number {a} is odd")

"""ACCEPT NAME AND AGE AND CHECK IF VALID TO VOTE OR NOT"""
# name_of_person=input("Enter your name :")
# age=int(input("Enter your age :"))

# if age>=18 :
#     print(f"Hi {name_of_person} , you are valid to vote")
# else :
#     print(f"{name_of_person} , you are not valid to vote")

"""RANGE FUNCTION"""
"""(start,end,steps) end ke pehele stop hoga"""

# a=range(1,20,1) 
"""or"""
# here it starts form 0 to 20
# a=range(21)

# for i in a:
#     print(i)

"""reverse range"""
# put -1 to traverse backwards
# a=range(50,19,-1)
# for i in a:
#     print(i)

"""-ve to -ve"""
# for i in range(-5,-15,-1):
#     print(i)

"""LOOPS"""
"""table of 5"""
# for i in range(0,51,5):
#     print(i)

# a=int(input("Enter the number whose table you need"))

# for i in range(0,(a*10+1),a):
#     print(i)

# a="daksh"
# for i in range(5):
#     print(a[i])

# a="hello my name is daksh kumar sheregar and i am a btech student"
# print(len(a))
# for i in range(len(a)):
#     print(a[i])
"""or"""
# a="hello my name is daksh kumar sheregar and i am a btech student"
# for i in a:
#     print(i)


"""BREAK STATEMENT"""
# for i in range(1,21,1):
#     if i==15:
#         break
#     else:
#         print(i)


"""BREAK ELSE RELATION"""
""" if : break run else not run
    if :break not run else run"""
# for i in range(1,21,1):
#     if i==15:
#         print("Break is executed")
#         break
#     print(i)

# else:
#     print("Break not executed")

"""QUESTIONS ON LOOPS"""
"""take a number and print hello world n times"""
# a=int(input("Enter the number of times you want to print hello world : "))

# for i in range(1,a+1,1):
#     print("Hello world !!")

"""print natural numbers upto n"""
# n=int(input("Enter the last natural number : "))

# for i in range(1,n+1,1):
#     print(i)

"""reverse for loop n to 1"""
# n=int(input("Enter the last natural number : "))
# print("Reversing")

# for i in range(n,0,-1):
#     print(i)

"""take a number as input and print its table"""
# n=int(input("Enter the number whose table you want : "))

# for i in range(0,(n*10)+1,n):
#     print(i)

"""sum upto n terms"""
# n=int(input("Enter the nth term : "))
# sum=0

# for i in range(1,n+1,1):
#     sum=sum+i

# print(f"The sum is {sum}")

"""factorial of n terms"""
# n=int(input("Enter the nth number whose fact you want"))
# fact=1

# for i in range(1,n+1,1):
#     fact=fact*i

# print(f"The factorial of {n} is {fact}")

"""print sum of all even and odd numbers in a range"""
# n=int(input("The last number in the range : "))
# even=0
# odd=0

# for i in range(1,n+1,1):
#     if((i%2)==0):
#         even=even+i
#     else:
#         odd=odd+i

# print(f"The even sum is {even} and the odd sum is {odd}")

"""print all the factors of a number"""
# n=int(input("Enter the number whose factors you want : "))
# print("The factors are : ")

# for i in range(1,n,1):
#     if((n%i)==0):
#         print(i)

"""find if a number is a perfect number or not"""
# n=int(input("Enter the number that you want to check : "))
# print("The factors are : ")
# sum=0

# for i in range(1,n,1):
#     if((n%i)==0):
#         sum=sum+i
#         print(i)

# if(sum==n):
#     print("The number is a perfect number")
# else:
#     print("The number is not a perfect number")

"""Check wether a number is prime or not"""
# n=int(input("Enter the number to check prime or not : "))
# check=1

# for i in range(2,n,1):
#     if(n%i==0):
#         print(f"The number {n} is not a prime number")
#         check=0
#         break


# if(check==1):
#     print(f"The given number {n} is a prime number")

"""reverse a string without a built in function"""
# a="hello"

# for i in range(len(a)-1,-1,-1):
#     print(a[i])

"""Check if string is a palindrome or not"""
# word=input("Enter the string to check palindrome : ")
# check=1

# for i in range(0,len(word),1):
#     if(word[i] != word[len(word)-1-i]):
#         print("The word is not a palindrome")
#         check=0
#         break

# if(check ==1 ):
#     print("The word is a palindrome")

"""count no of letters and digits and symbols"""
# n=input("Enter the string you want to count : ")
# num=0
# let=0
# symb=0

# for i in n:
#     if(ord(i)>47 and ord(i)<58):
#         num=num+1
#     elif((ord(i)>64 and ord(i)<91) or (ord(i)>96 and ord(i)<123)):
#         let=let+1
#     else:
#         symb=symb+1

# print(f"the string {n} has {num} numbers {let} letters and {symb} symbols")


"""WHILE LOOP"""

# a=30

# while a>=0 :
#     print(f"The number is {a}")
#     a=a-1


"""seperate the digits of a number and print it in seperate line"""

# n=12345

# while n>0:
#     print(n%10)
#     n=int(n/10)

"""accept a number and print its reverse"""

# n=int(input("Enter a number to print its reverse : "))

# while n>0 :
#     print(n%10)
#     n=int(n/10)



"""Accept a number and check if it is a palindrome or not """

# n=int(input("Enter a number to print its reverse : "))


# forv=n
# rev=0
# check=0

# while n>0 :
#     rev=rev*10 + (n%10)
#     n=n//10

# print(f"The right way is {forv} and the reverse is {rev} ")


# while (rev and forv)>0 :
#     if (rev%10) != (forv%10) :
#         check=1
#         print(f"The number is not a palindrome ")
#         break
#     else :
#         rev=rev//10
#         forv=forv//10




# if check==0 :
#     print(f"The number is a palindrome ")


"""Creating a random number guessing game"""
"""RANDOM LIBRARY"""

# import random

# num = random.randint(1,11)
# print(num)

# n=int(input("Enter the number to guess : "))
# if num==n :
#     print("you are correct")

# else :
#     while n!=num :
#         if num==n :
#             print("you are correct")

#         else :
#             print("Sorry try again")

#         n=int(input("Enter the number to guess try again : "))


# print("you are correct")


"""FUNCTIONS"""
# age =10
# name="daksh"
# def hello(name,age ) :
#     print(f"Hi { name } user")
#     age=age+1
#     print(f"your age is {age}")


# hello(name,age)




# def adding(a,b) :
#     sum=a+b
#     print(f"sum is : {sum}")

 
# adding(10,20)



"""PART 2 MAIN PARTS """
"""DATA STRUCTURES """

"""LISTS use of square brackets"""
"""mutable , allow duplicates, multiple data types can be present means heterogeneous, ordered means maintains sequence means access 
using index"""
# a=[12,13,14,15,16]
# print(a[0])


#  modify
# a[0]=10

# indexing , slicing
# print(a[0:3:1])


"""list traversal"""
# a=[12,13,14,15,16]

# for i in range(len(a)):
#     print(a[i])

# # or 

# for i in a:
#     print(i)

"""METHODS of a LIST"""
# to see methods
# a=[12,13,14,15,16]
# print(dir(a));

# # to see methods and its use cases
# help(list)

# a.append(6)
# a.insert(2,100)
# a.extend([1,2,3])
# a.remove(3)
# popped_num=a.pop(1)
# print(popped_num)
# a.sort()
# a.reverse()
# index=a.index(100)
# print(index)

# for i in a:
#      print(i)


"""QUESTIONS ON LIST"""
"""PRINT POSITIVE AND NEGATIVE ELEMENTS OF LIST"""

# a=[1,-1,2,-1,3,-1]
# neg=0
# pos=0

# for i in a:
#     if i>0:
#         pos=pos+1
#     if i<0:
#         neg=neg+1

# print(f"the number of pos :{pos} and neg:{neg}")
        
"""PRINT MEAN OF LIST ELEMENTS"""
# add=0
# a=[100,150,200]

# for i in a:
#     add=add+i

# mean=add/len(a)

# print(f"the mean is :{mean}")


"""FIND THE GREATEST ELEMENT AND PRINT ITS INDEX TO"""
# a=[100,200,500,400,300]
# greatest=0
# index_greatest=0

# for i in range(len(a)-1):
#     if a[i]>a[i+1]:
#         greatest=a[i]
#         index_greatest=i


# print(f"the greatest element is {greatest} and the index is {index_greatest}")

"""find the second greatest element"""
# a=[100,200,500,400,300]
# for i in range(len(a)-1):
#     for j in range(len(a)-1-i):
#         if(a[j]>a[j+1]):
#             temp=a[j]
#             a[j]=a[j+1]
#             a[j+1]=temp

# print(f"the second greatest element is {a[len(a)-2]}")


"""CHECK IF LIST IS SORTED OR NOT"""
# a=[100,200,250,300]
# valid=1

# for i in range(len(a)-1):
#     for j in range(len(a)-i-1):
#         if a[j]>a[j+1]:
#             valid=0


# if valid==1:
#     print("The list is sorted")
# else:
#     print("List is not sorted")


"""TUPLE SMALL OPEN BRACKET"""
# a=(1,2,3,4,5)

# print(type(a))

"""tuples are immutable cant change once declared , duplicates allowed, ordered, heterogeneous"""
"""only difference between lists and tuple is mutability
list : mutable .. tuples : not mutable
whereas
both list and tuples are ordered,heterogeneous and allow duplicates"""

"""traversal same as lists"""

# a=(1,2,3,4,5)
# for i in a:
#     print(i)
# # or
# for i in range(len(a)):
#     print(a[i])


"""Methods os tuples"""
# t=(1,2,3,4,5,6,6,5)


# index_of_5=t.index(5)
# count_of_5=t.count(5)

# print(f"the first index of 5 is {index_of_5} and count is {count_of_5}")

"""tuple unpacking :: here a has 1 b has 2 c has 3 and d has 4"""
# a,b,c,d=(1,2,3,4)
# print(a)
# print(b)
# print(c)
# print(d)


"""SETS data structure done by applying curly brackets"""
# a={1,2,3,9,"hello",4,5}

"""sets are mutable but , no duplicates unique elements, unordered cant access index values, and are semi heterogeneous not store 
everything only string ,number and tuples as they use hash function
basically  hashing is different for each different execution set takes a large space and saves it there no specific order only 
immutable hashable things are used in sets ... so cant save lists and dict not allowed"""

"""traversal of sets so no indexing wala method"""

# for i in a:
#     print(i)


"""sets method"""

# a={1,2,3,4}

# a.add(5)
# a.remove(5)
# print(a)
# pop_item=a.pop()
# print(a)
# a.clear()
# print(a)

"""special set methods"""

# a={1,2,3,}
# b={3,4,5}

# union_set=a.union(b)
# intersection_set=a.intersection(b)
# difference_set=a.difference(b)
# sym_difference=a.symmetric_difference(b)

# print(union_set)
# print(intersection_set)
# print(difference_set)
# print(sym_difference)

# # also use compound operations
# b-=a
# print(b)


"""DICTIONARY data structures with key value pairs (hash mapping)"""

# d={
#     1:"hello",
#     2:"world"
# }
# print(type(d))

"""mutable keys cant be changed but its vales can be changes ,keys must be unique duplicate exist for values, ordered insertion
heterogeneous"""

# a={
#     10:100,
#     20:200,
#     30:300
# }

# print(a[10])
# print(a)

# CRUD operations creating updating deleting and reading operations performed on the values and not on the keys
# a[50]=500
# a[10]=110
# del a[10]

# print(a)

"""dictionary traversing we can traverse both key and values but default loop is set on the keys"""
# a={
#     10:100,
#     20:200,
#     30:300
# }

# for i in a :
#     print(f"{i} : {a[i]}")

# # or
# for i in a.values():
#     print(i)

# help(dict)


"""dict methods"""
# a={
#     10:100,
#     20:200,
#     30:300
# }

# a.clear()
# print(a)


# deep and shallow copy
# deep copy means changes in b is showed in a also
# a=[1,2,3,4,5]
# b=a
# b[0]=100
# print(a)

# shallow copy
# a=[1,2,3,4,5]
# b=a.copy()
# b[0]=100
# print(a)
# print(b)

"""QUESTIONS"""
"""write a script to merge two python dictionaries"""
# a={
#     1:10,
#     2:20,
#     3:30
# }

# b={
#     4:40,
#     5:50,
#     6:60
# }


# for i in b:
#     a[i]=b[i]
 
# print(a)


"""write a program to add all the values in dictionary"""
# a={
#     1:10,
#     2:20,
#     3:30
# }

# sum=0

# for i in a.values():
#     sum+=i

# print(sum)

"""count the frequency of each element in a list"""
# a={
#     1:10,
#     2:20,
#     3:30,
#     4:40,
#     5:20,
#     6:10
# }

# b={0,}

# c=[]

# d={}

# for i in a.values():
#     b.add(i)
    
# for i in a.values():
#     c.append(i)

# for i in b:
#     if(i==0):
#         continue
#     d[i]=0

# for i in b:
#     for j in c:
#         if(i==0):
#             continue
#         if(i==j):
#             d[i]=d[i]+1

# print(d)


# # in a list

# a=[1,1,1,2,2,2,3,3,3,3,4,4]

# d={}

# for i in a:
#     if i in d.keys():
#         d[i]+=1
#     else:
#         d[i]=1

# print(d)


"""COMBINE TWO DICTIONARY BY ADDING IF SAME ELEMENTS"""
# a={
#     1:1,
#     2:2,
#     3:3
# }

# b={
#     1:1,
#     4:4,
#     3:3
# }

# for i in b:
#     if i in a.keys():
#         a[i]=a[i]+b[i]
#     else:
#         a[i]=b[i]

# print(a)

"""EXCEPTION HANDLING """
"""there can be syntax error like no parentheses ,, other error are zero error like 10/0 ,, also there is tab error
apart from all these exceptions 

try block : code enclosed in this block if it might cause an exception
except block : handle exception if it occurs"""

# a=int(input("Enter the number to divide with 10 :"))

# try:
#     print(10/a)

# except ZeroDivisionError:
#     print("sorry you cannot divide by zero")

# print("OK the division is done")

"""like this there might be more errors so you can do this"""
# a=int(input("Enter the number to divide with 10 :"))

# try:
#     print(10/a)

# except Exception as err:
#     print(f"sorry there is an error as {err}")

# print("OK the division is done")

"""there is an else block so if except block runs else block doesnot run and if the else block runs except dosent run"""
# a=int(input("Enter the number to divide with 10 :"))

# try:
#     print(10/a)

# except Exception as err:
#     print(f"sorry there is an error as {err}")

# else:
#     print("no error found")

# print("OK the division is done")

"""also there is finally block that runs no matter what"""
# a=int(input("Enter the number to divide with 10 :"))

# try:
#     print(10/a)

# except Exception as err:
#     print(f"sorry there is an error as {err}")

# else:
#     print("no error found")

# finally:
#     print("The finally block is running")

# print("OK the division is done")

"""raise throws the exception manually"""
"""example create a program for students to be excepted in the club if age between 10 to 18 if 
not generate an error and handle it"""

# age=int(input("Enter the age foe the club"))

# try:
#     if age<10 or age>18:
#         raise ValueError("your age must be between 10 to 18")
#     else:
#         print("Welcome to the club")


# except Exception as err:
#     print(f"An error hs been triggered as {err}")

# print("The is after all the blocks")

"""FILE HANDLING """
"""file handling means CRUD operations : creating ,  reading , updating , deleting operations in a file
have to use open() function to open the python file
open( r'filepath' )"""

# p=open(r'C:\python_full\hello.txt')

# print(p.read())

# if the current file to read 
# q=open(r'C:\python_full\main.py')
# print(q.read())

"""
mode    description
r       read(default)-file must exist
w       write-creates file and overwrites
a       append - adds in the end of the file
x       creates new file , fails if it exists
"""

r=open('superman.txt','w')
r.write("yoo whats up my name is Daksh and i am an AI ML student in MIT ")
r.close()

# but w overwrites it so 'a' is used to append in the end
r=open('superman.txt','a')
r.write("adding more to this file")
r.close()


