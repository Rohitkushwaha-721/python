#                                                  DATA STURCTURE                                  #

# 1. List 
# 2. Touple
# 3. Set 
# 4. Dictnory



#           LIST  

# Syntax of List 

# l = [12,13,14,15,40,50]

# print(l)


#  Super Power of List 🦾🦾

# 1. Heterogenous Nature -->
# a list can store any kind of data type at the same time 
# like example 

# a = [ 12,13,2 ,"Hello", [ 1,2,3 ],Ture, (1,2,3), print("Hello")]


# 2. Ordered -->

# a = [ 10,20,30,40,50]

# print(a[0:2])


# 3. Mutable -->
# YOu can change any value of list.

# a = [ 10,20,30,40,50]
# a[2] = 30
# print(a)


# 4. Duplicates -->
# List can store Duplicate items.

# a = [12,12,12,12,12,12,12,12,12]


# 5. List Traversing.

a = [10,20,30,40,50,]

# Method 1 :- Traversing over element. 

# for i in a:
#     print(i)

# Method 2 :- Iterating over index.

for i in range(len(a)):
    print(f"{i} -> {a[i]}")
