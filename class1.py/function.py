


# copy = a 
# rev = 0 
# while a > 0 :
#     rev = rev * 10 + a%10 
#     a = a//10

# if copy == rev:
#     print (" palindrome number ")     

# else: 
#     print("not a palindrome  ")


# the problem 




# solution to this problem is function and lets see the suntax 

# inbuild function 
# example 


# user defined function

# def hello():
#     print("Hello how are you doing ? ")
# hello()

# def palindrome (a):
#     copy = a 
#     rev = 0 
#     while a > 0 :
#         rev = rev * 10 + a%10 
#         a = a//10    

#     if copy == rev:
#         print ("Palindrome number ")     

#     else: 
#         print("Not a palindrome  ")

# a = 121
# b = 232
# c = 434
# d = 565

# palindrome (a)
# palindrome (b)
# palindrome (c)
# palindrome (d)



# Date 21/12/2026 class function

# You can have multiple Arguments and Parameter


# def addition(a,b,c):
#     print(f"Your 3 number sum is {a+b+c}")

# addition(12,12,12)


# Types of Argument / Parameter 

# 1. Positional Arhuments


# def info(name,age,number,email):
#     print("My name is {name}" )
#     print("My age is {age}" )
#     print("My number is {number}" )
#     print("My email is {email}" )


# Situation :- 1 --> You have to provide age before name 

# You have dedault / keyword arguments

# info( "Rohit" ,19, 9755737440 , " rohitkushwaha713713" )

# You can not use positional argumets after keyword argument 


# Situation 2. --> You don't have the number of one student 

# Here you can use default parameter 

# def info(name,age,email,number = None,):
#     print("My name is {name}" )
#     print("My age is {age}" )
#     print("My number is {number}" )
#     print("My email is {email}" )


# info( "Rohit",19,"roitkushwaha@gmail.com", 1235677)

# After default parameter you van not write normal parameter



# Stack Memory 

# def hello1():
#     hello2()
#     print("hello1 ")

# def hello2():
#     hello3()
#     print("hello2 ")

# def hello3():
#     hello4()
#     print("hello3 ")

# def hello4(): 
#     print("hello4")

# hello1()    




# def hello():
#     print(" how are you ")
#     return " what is your name "


# a = hello()
# print(a)

# def hello():
#     return" how are you "
#     return " what is your name "

# a = hello()
# print(a)


# Print number from 1 to 1000

# you can not use for loop
# you can not use while loop
# you cann't write print 1000 time 

def numbers(n):
    if n == 6:
        return None

    print(n)
    numbers(n+1)
    
numbers(1)


def numbers(n):
    if n == 6:
        return(n+1)

    numbers(n+1)
    print(n)


numbers(1)
