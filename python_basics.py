

#Day 4

print("Hello World")
print(5)
print("by by",5)
print(392/6)

#Day 5

#escape sequence character
print("hey i am a good boy \n and she is a good girl")
# how to comment out something
# press ctrl+/ to comment/uncomment out a line or paragraph
#i can can comment out a line after the code , ex.
print("hello world") #this will work for real
# #-- this symbol's name is pound
#multiline comment
#to do this add triple single quotes before and after you lines to comment them out '''__'''  or triple double quote works too
'''
this is testing of multiline commenting
hope it goes well
'''
#escape sequence character
#backslash followed by the character you want to insert
#\n is called escape seq character , it is used to enter characters in strings
#if you want to write "good boy" , then you could have difficulties while doing so , hence we add a escape seq char \ and then "good boy again \", example is here
print("hey i am a \"good boy\" \n and she's a good girl")

#      optional
#      #separator
#if you want to add multiple things in your print statement and wanna separate them from each other you can use "~" , ex. is here
print("hey" , 6, 7, sep="~")
#after separator another parameter is end , it can end the statement and put the value , see example
print("hey",6,6,7,sep="~" ,end="---" )
print("hello")
print("hey",6,6,7,sep="~" ,end="---\n" )
print("hello")

#day 6

#variables
a=1
print(a)
#mine mistake --- variables don't have double quotes
b="hello"
print(b)
# variable types---
# a=1 (integer)
# b=True (Boolean)
# c="hello world" (string)
# d= none (none type variable)

#Datatypes
#Datatypes specifies the type of data variable holds
#lets suppose if a=3282 and b="hello" and we do print(a=b) , then it'll show us error cuz one is string and other is integer , so here comes datatypes
 #example
a1 = 1
b1 = True
c1 = "hello world"
d = None
print(a1)
print(b1)
a2 = 9
e=0.3
f=complex(1 , 2)
print(a1 + a2)
print("the type of a1 is ", type(a1))
print("the type of b1 is ", type(b1))
print("the type of c1 is ", type(c1))
print("the type of e is ", type(e))
print("the type of f is ", type(f))

#Day 7
#Operators __Python has different types of operators . To create a calculator we require arithmetic operators.
#ex. addition subtraction ....

#Addition
#Subtraction
#Multiplication
#Division
#Floor Division (if you only wanna write digits which are left to the point (2.5=2)
#Modulus(remainder after division
#Exponential( power)
#ex-----

print(5+6)
print(15-6)
print(15*6)
print(15/6) #=2.5
print(15//6)#2(remainder)
print(5%3) #2
print(5**3) #5^3


#Exercise 1 (solving through lecture)
#Create a calculator capable of performing addition, subtraction, multiplication, and division operations on two numbers
#Your program should format the output in readable manner

# Solution

#let's firstly define two variables x and y
print ("Calculator")
n=2
m=3
print("The value of", n, "+", m, "is:" ,n+m)
print("The value of", n, "-", m, "is:", n-m)
print("The value of", n, "*", m, "is:", n*m)
print("The value of", n, "/", m, "is:", n/m)

#Day 8
# Typecasting
#The conversion of one data type into the other datatype is known as type casting in python or type conversion in python.
#Python supports a wide variety if functions like: int(), float(), str(), ord(), hex(), oct(), tuple(), set(), list(), dict()
#etc for the type casting in python
 #There are two types of typecasting
 #1) Explicit Conversion
 #2) Implicit Conversion
 #ex. "3" is a string , 3 is an integer
 # lets do an example
 #int(a) means it will firstly convert it into integer
h="1"                         #we asked python to
g="6"                         #convert string to an integer
print(int(h) + int(g))        #so this is called Explicit Typecasting

#let's do a little advance version of this
string = "15"
number = 7
string_number = int(string) #throws an error if the
#string is not a valid integer
sum = number+string_number
print("The sum of both the numbers is: ",sum)

#Implicit - it will itself convert lower order higher order , ex-
v=1.8
i=2
print(v+i)
#it changed integer to float itself to get the accurate answer

#day 10

#user input
#basic example

# a=input()
# print (a)

#now let's get some advance

# s=input("Enter your name here:")
# print("Your name is", s )

#let's do some other things
# j=input("first number is:" )
# w=input("second number is:")
# print (int(j)+int(w))

#----------------always remember that the python takes input as a string , so you have to change it to the integer firstly--------------------

#day 11

#Strings
#In python , anything that ou enclosed between double quotes or single quotes are known as strings. A string is essentially
#a sequence or array or textual data. Strings are used when working with unicode characters
#ex "Harry" , 'Lovish'
#one line can't have two double quotes so it's better you start it with single quotes and in between put a double quote
#if you want ro write too much in your variable , just start it with triple single quotes and ends it with the same

#if you want to print specific character of the string, you can do it by
a7= "Lovish here"
print(a7[4])             #start count from 0

#day 12

#String slicing and operations
#Length of a string
#we can find the length of string using len() function
#EX.
names= "Harry,Shubham"
print(len(names))
#another example -
fruit="mango"
len1=len(fruit)
print("mango is a", len1, "letter word")
print(fruit[0:3])                   #this is known as slicing , you can print only your picked letters like first two or centred three.
print(fruit[:4])                    #always remember it only prints upto n-1 so if the word is apple, you wrote [0:4] , so it will print "appl"
print(fruit[1:3])                   #assumption was apple
print(fruit[0:-3])                  #in case of negative slicing python automatically adds print(fruit[0:[len(fruit)-3]) , so the answer is ma
print(fruit[-1:len(fruit)-3])       #in this case python will interpret len of fruit=5 , so 5-1=4,5-3=2 so[4,2] don't make any sense so nothing will be printed
print(fruit[-3:len(fruit)-1])       #however in this case it will do [2,4] and all set ,,,,,,,,,, including 2 but not 4 (remember n-1)

# day 13
#String Methods in python
#-------------------------------Strings are Immutable , you can't change but can make a copy of it------------------------------------------

a13= "Jaswal"
print(a13.upper())
print(a13.lower())

#rstrip() ---- it removes any trailing characters

a12="Rajput!!!!"
print(a)
print(a12.upper())                      # removes only trailing characters like xyz___ but not the leading characters like ___xyz
print(a12.lower())
print(a12.rstrip("!"))

#replace() ------    it replaces all occurrences of a string with another string

print(a12.replace("Rajput","Thakur"))       #remember it will change all the "Rajput" from the code (all occurences)

#split() ----- The split method splits the given string at the specified instance and returns the separated strings as list items

a11 = "!!!Harry!! !!!!!!!!!! Harry"
print(a11.split("  "))                               #it will convert the string to list so basically splits them

#capitalize() ---- it turns only the first character of the string to uppercase and all other characters of the string are turned to lowercase.
#The string has no effect if the first character is already uppercase.

blogHeading = "introduction to JS"
print(blogHeading.capitalize())           #if we mistakenly have written other words in capital letter , so it will automatically correct it
# and only turns the first letter to capital. let's see an example----
blogHeading2 = "introduction tO jS"
print(blogHeading2.capitalize())

#center() ---- The center() method aligns the string to the center as per the parameters given by the user.

str1 = "here is a tired coder"
print(str1.center(100))
print(len(str1))                             # it printed the actual length of the string.
print(len(str1.center(100)))                 # it signifies the length of the output , the output is adjusted in this length after some space
#but my own study shows that there is a deflection for one unit , for instance this string is 21 characters long but as we put 21 or 22 in center()
#it doesnt work , it starts working at 23 characters length.

#The count() method returns the number of times the given value has occured within the string .

str2 = "Abracadabra"
print(str2.count("a"))           # ok! so it didn't include "A"

#endswith() ----- The endswith() method checks if the string ends with a given value. if yes it will returns true else false.

str3 = "Welcome to the Console !!!"
print(str3.endswith("!!!"))
#we can even also check for a value in between the sting by providing start and end index position.
str3 = "Welcome to the Console !!!"     # i can rewrite a variable in a python program.
print(str3.endswith("to", 4, 10))
print(str3.endswith("to", 4, 11))

# find() --- It searches for the first occurence of the given value and returns the index where it is present . If given value is absent from the string
# it returns -1

str4 = "He's name is Dan, he is an honest man"
print(str4.find("is"))                  # It ignored He's and only considered "is"


#Index() --- It is similar to the find() method. It searches for the first occurence of the given value and returns the index where it is present.
# If given value is absent from the string then raise an exception.

print(str4.index("is"))

# Isalnum() ---- It returns true if the entire string only consists of A-Z, a-z, 0-9 (Alphanumeric). If any other punctuations are present, then it returns false.

str5 = "No amount of money can ever buy a second of time - Tony Stark"
print(str5.isalnum())             # cuz variable included "-"

#isalpha() --- It returns true only if the entire string only consists of A-Z, a-z . If any other characters or numbers(0-9) are present, then it returns false.
print(str5.isalpha())

#islower() -- it returns true if all the characters in the string are lowercase, else it returns false.
str6 = "hello world"
print(str6.islower())

#isupper() -- it returns true if all the characters in the string are uppercase, else it returns false.
str7 = "HELLO WORLD"
print(str7.islower())

#isprintable() --- It returns true if all the values within the given string ar printable , else returns false .
str8 = "I wish you happy diwali\n "    # false cuz \n isn't printable, proof is below__
print(str8.isprintable())
print(str8)         #output only includes "I wish you happy diwali" , but a new empty line character is printed.


#isspace() -- It returns true only and only if the string contains white spaces, else returns false.
str9 = "       "
print(str9.isspace())

#istitle() --- It returns true only if first letter of each word of the string is capitalized, else it returns false.
str10 = "To Kill a Mockingbird"
print(str10.istitle())          #false cuz "a" is there.

#startswith() --- Checks if the string starts with the given value , if yes , it returns true else false.
str11 = "It was magnificent"
print(str11.startswith("It"))    #if we put "it" in the method , it will not work.


#swapcase() -- it changes the character casing of the string. Upper case are converted to lower case hence vice versa.
str12 = "i am inevitable"
print(str12.swapcase())


#title() --- it capitalizes each letter of the word within the string.
str13 = "His name is Dan, he is an honest man"
print(str13.title())




# Day 14





# #If-Else statement

# sometimes the programmer needs to check the evaluation of certain expression(s), whether the  expression evaluates to be true or false.
#Based on this condition, the conditional statement are further classified into following types:

#if
#if-else
#if-else-elif
#nested if-else-elif






#Basic knowledge -------


# a = int(input("Enter your age: "))
# print("Your age is:",a)
# if (a>18):
#    print("You can drive")            This space before the word print is called indentation in python. This signifies that this block is still in the
                                    #if condition. If we do not give this space then it will print always because the block is now not in any condition.
# else:
#    print("You cannot drive")
#
# #Conditional operators ___ >,<,>=,<=,!=,== (greater than, less than , greater than equal to, less than equal to, not equal tp , equal to)
# #example---
# print(a>18)     #False
# print(a<18)     #False
# print(a>=18)    #True
# print(a<=18)    #True
# print(a==18)    #True
# print(a!=18)    #False


#an if else statement evaluates like this


applePrice = 210
budget = 200
if(applePrice<=budget):
    print("Alexa, buy apples to the cart")
else:
    print("I ain't hungry alexa")


# #self example----



# MacbookPrice = 100000
# budget = int(input("Kindly write your budget: "))
# if(budget<=MacbookPrice):
#     print("add to the cart")
# else:
#     print("Sorry, you are out of budget for now")



#elif-statement


num = 420
if (num>0):
    print("Number is positive")                           #Always remember it goes on brick by brick.
elif (num<0):                                             #420 didn't work cuz statement has executed alr.
    print("Number is negative")
elif (num==420):
    print("Number is Sus")
else:
    print("Number is 0")
print("Code worked well.")                                #It will execute no matter what after the statement satisfies.


#Nested if statements

num2 = 22
if(num2<0):
    print("Number is negative")
elif(num2>0):
    if(num2<=10):
        print("Number is between 1 to 10")
    elif(num2>10 and num2<=20):
        print("Number is between 11 to 20")
    else:
        print("Number is greater than 20")
else:
    print("number is 0")


           #Day 16 , 15 was an exercise

# Matchcase



# y = int(input("Please enter your age: "))
# match y:
#     case _ if y>0 and y<=13:
#         print("yo! Gen alpha")
#     case _ if y>13 and y<=29:
#         print("Hi, gen Z")
#     case _ if y>29 and y<=44:
#         print("Hello, Millenials")
#     case _ if y>44:
#         print("Greetings")

#Another code

# d=int(input("enter the marks:"))
# match d:
#    case _ if d>= 0 and d<= 34:
#       print("failed!")
#    case _ if d>= 35 and d<=49:
#       print("You have got a C")
#    case _ if d>= 50 and d<= 59:
#       print("You have got a C+")
#    case _ if d>= 60 and d<= 69:
#       print("You have got a B")
#    case _ if d>= 70 and d<= 79:
#       print("You have got a B+")
#    case _ if a >= 80 and a <= 89:
#       print("You have got an A")
#    case _ if d>= 90 and d<= 99:
#       print("You have got an A+")
#    case _ if d==100:
#       print("You have got an AA")


               #day 17


#Loops

#Sometimes a programmer wants to execute a group of certain number of times. This can be done using loops, based on this loops are further classified into
#following main types-
# (1) The For loop
# (2) While loop

#1) The for loop
# the loops can iterate over a sequence of iterable objects in python . iterating over a sequence is nothing but iterating over strings, lists, tuples
#, sets and dictionaries

#Iterating over a string ----

name = "Abhishek"
for i in name:
    print (i)
#I can now iterate it further
    if i=="b":
        print("This is something special")

#Iterating over a string ----

colors = ("Red","Blue","Green","Purple")
for color in colors:
    print(color)
    if color == "Red":
        print("Red is my favorite")
    elif color=="Blue":
        for x in "blue":
            print (x)
        else:
            print("Nothing special about this color")


#Range
#what if we do not want to iterate over a sequence? What if we want to use for loop for a specific number of times ?
#Here we can use the range function

for k in range(5):
    print (k)              #output if from 0 to 4
for k1 in range(5):
    print(k1+1)            #output is from 1 to 5
for k2 in range(0,8):
    print(k2)              #output is from 0 to 7
for k3 in range(0,3):
    print(k3+10)           #output is from 10 to 12

# there are three parameters of the range ,start, end and step , we have alr learned the first two
#steps , it basically skips the amount of data we have entered, let's see it by an example

for k in range(1,12,2):                 # we can use k many times
    print(k)                            # so basically it printed 1 to 12 by skipping 2 characters every time


             #day 18

#While loop
#While loop executes statements while the condition is true. As soon as the condition becomes false, the interpreter comes out of the while loop.
i=0
while i<3:
    print (i)
    i=i+1

#Do while loop in python
#do while is a loop in which a set of instructions will execute at least once (irrespective of the condition) and then the repetition of the loop's body
#will depend on the condition passed at the end of the while loop. It is also known as an exit controlled loop

#How to emulate do while loop in python?
#To create a do while loop in python, you need to modify the while loop a bit in order to get similar behaviour to a do while loop.
#The most common technique to emulate a do while loop in python is to use an infinite while loop with a break statement wrapped in an if statement that checks
#a given condition and breaks the iteration if that checks a given condition and breaks the iteration if that conditions becomes true.

#example -
# while True:
#     number = int(input("Enter a number: "))
#     print(number)
#     if not number > 0:
#         break



                      #day 19

 #Break and Continue statement

 #The Break statement enables a program to skip over a part of a code. A Break statement the very loop it lies within
#for ,for loop

for s in range(12):
    if s == 10:
        break
    print("5 X", s+1, "=", 5 * (s+1))
print("Loop ko chhodkar nikal gya")

#for continue in for loop

for d in range(12):
    if d == 10:
        continue
        print("Skip the iteration")
    print("5 X", d, "=", 5 * d)

    #Another Example

for f in (2,3,4,5,6,7,8,9,10):
    if f%2!=0:
        continue
    print(f)


          #Day 20

#Python Functions

"""A function is a block of code that have a large amounts of code, it is advisable to create or use existing functions that make the program flow
organized and neat.
There are two types of functions:
built in functions
user defined function

Built in function:


These functions are defined and pre defined and pre coded in python. Some examples of built in functions are as follows:
min, max, len, sum, type, range, dict, list, tuple, set, print etc"""













