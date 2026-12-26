#=========control flow statement - LOOPS=========#

# There are two types 
# 1. For Loop121
# 2. While Loop 


# 1. //====== For Loop ======//


# for var in range (1, 1001 ):
#     print(" Rohit  ")

# 20 - > 70 
# -20 -> 20 
# 80 -> -50 


# for var in range (-20 , 21 ):
#     print(" Rohit  ")   
    
#for var in range (-20 , 21 ):
#    print(" Rohit  ")  

# print the table of 5 



# a = int(input( " enter your number :- "))
# for i in range ( a, a*10+1 , a ):
#     print (i)

# a = int(input( " enter your number :- "))
# for i in range ( a ):
#     print (" Hello World ")




# n = int(input("Enter your number :- "))

# for i in range(n, 0 , -1):
#     print( i)
    



a = int(input("Enter your number :- "))

for i in range( 1 , 11 ):
    print(f" {a} * {i} = {a*i}")




# a = int(input(" Enter your number :- "))

# sum = 0 

# for i in range(1, a+1 ):
#     sum = sum + i

# print(f" your sum till {a}23 is {sum }") 
   


# a = int(input(" Enter your number :- "))

# multiply = 1 
# for i in range( 1, a+1):
#     multiply = multiply * i


# print(f" your fact. till {a} is { multiply}")







# a = int(input(" Enter your number :- "))

# odd_sum = 0 
# even_sum = 0

# for i in range(1,a+1):
#     if i%2 == 0:
#         even_sum = even_sum + i

#     else :
#         odd_sum = odd_sum + i 

# print(f" sum of Odd number {odd_sum} and sum of Even number {even_sum} ")
 

# a = int(input (" Enter your number :- "))



# for i in range (1 , a+1 ):
#     if i % 3 == 0 or i % 5 == 0 :
#         print(i)
#     else i % 3 == 0 and i % 5 == 0 :


# a = int(input( " Enter your number :- "))

# count = 0 
# for i in range(1, a+1):
#     if a%i==0 :
#         count = count + 1 
#         print(i)

# if count == 2:
#     print(" Your number is prime ")

# else:
#     print(" Your number is not prime")    



# a = int(input( " Enter your number :- "))

# sum = 0 
# for i in range(1, a//2+1):
#     if a%i==0 :
#        sum = sum + i 
        
# print(f" sum of all factors:- {sum}")   



# a = int(input( " Enter your number :- "))

# sum = 0 
# for i in range(1, a//2+1):
#     if a%i==0 :
#        sum = sum + i 

# if sum == a :
#     print( " Your number is perfect. ")


# else:
#     print(" Your number is not perfect")


#         Break , Continue , Else 



# for i in range(1,101):
#     if i%2 != 0:
#         continue
#     print(i)



# Prime number 
# Approach 1


# a = int (input(" Enter your number :- "))

# for i in range( 2,a//2+1):
#     if a%i == 0:
#         print(" Your number is not prime.")
#         break

# else:
#     print(" Your number is prime.")




# HCF of 2 Number

# a = int(input(" Enter your first number :- "))
# b = int(input(" Enter your second number :- "))
# c = int(input(" Enter your third number :- "))
# if a >b:
#     for i in range(c, 0 ,-1 ):
#         if a%i == 0 and b%i == 0 and c%i == 0 :
#             print(f" HCF is {i}")
#             break

# elif:
#      for i in range(b , 0 , -1 ):
#         if a%i == 0 and b%i == 0 and c%i == 0:
#             print ( f" HCF is this {i} ")
#             break

# else:
#     for i in range(a , 0 , -1 ):
#         if a%i == 0 and b%i == 0 and c%i == 0 :
#             print ( f" HCF is this {i} ")
#             break 
# 
# 
# 
 
# a = int(input(" enter your first number:-  "))
# b = int(input(" enter your second number:-  "))   

# if a > b :
#     for i in range( 1 , a+1):
#         if a*i % b == 0:
#             print(f"LCM is {a*i}")
#             break

# else:
#     for i in range( 1 , b+1):
#         if b*i % a == 0:
#             print(f"LCM is {b*i}")
#             break      


# Strong Number 

# n = int(input(" Enter yout number :- "))
# copy = n
# sum = 0
# while n>0:
#     z = n % 10 

#     fact = 1 
#     for i in range(1,z+1):
#         fact = fact * i
#         print(fact)

#     sum = sum + fact 


#     n = n//10 

# if copy == sum:
#     print (" your number is strong")

# else:
#     print("not a strong number")


# find all the digits that are prime in a number

# n = int(input(" Enter your number :- "))
