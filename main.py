# a=10
# b=15
# if a>b:
#     print(a)
# else:
#     print(b)
    
# gender=(input("enter your gender:"))
# if gender=='male':
#     print("good morning sir")
# else:
#     print("good morning ma'am")    

# a=15
# if a%2==0:
#   print("even")
# else:
#   print("odd")

# user=input("enter your name:")
# age=int(input("enter your age:"))
# if age>=18:
#     print("hello user you are a valid voter")
# else:
#     print("you are not a valid voter")

#factor

n=int(input("enter your number:"))
for i in range(1,n):
  sum=0
  if n%i==0:
    sum=sum+i
    print(sum)


# n=int(input("enter your name;"))
# sum=0
# for i in range(1,n):
    
#    if n%i==0:
#       sum=sum+i
# print(sum)
# if sum==n:
#         print("its a perfect number")
# else:
#         print("not a perfect number")

    #prime or not
# n=int(input("enter your number:"))
# count=0
# for i in range(1,n+1):
#  if n%i==0:
#     count=count+1
# if count==2:
#   print("your number is prime")
# else:
#   print("your number is not prime")

# n=int(input("enter your number:"))
# for i in range(1,11):
#     product=n*i
#     print(f"{n}*{i}={product}")


# a=int(input("tell your number"))
# copy=a
# rev=0
# while a > 0 :
#     rev= rev*10+a%10
    
#     a=a//10
# if copy==rev:
#     print("pallindrome number")
# else:
#     print("not a pallindrome number")    

# Q.random number guessing game
# import random

# num = random.randint(1,10)
# # print(num)
# tries=0
# while True:


#     guess = int(input("please guess your number :-"))

#     if num== guess:
#       tries+=1
#       print(f'you are right you guessed right number in {tries} tries')
#       break

#     elif num<guess:
#        print("go little lower") 
#        tries+=1
#     elif num>guess:
#        print("go little higher")
#        tries+=1    
#     else:
#        tries+=1
#        print("sorrry")    

#FUNCTIONS

#functions are the reusable block of code that can be executed by calling the function name
#user defined function

# def hello():
#    print("hello , I am hello function")

# hello()

# def sum(a,b):
#     print(f"the sum of your number is {a+b}")

# sum(2,4)
# sum(20,28)

#default ARGUMENT

# def hello(name , age):
#     print(f"hello my name is {name} and age is {age}")

# hello(age=21,name="archana")

#pallindrome string

# def pallindrome(str):
#    rev =""
#    for i in range(len(str)-1,-1,-1):

#         rev =rev + str[i]
#    if rev == str:
#        print("pallindrome")
#    else:
#        print("not pallindrome") 

# pallindrome("NAMAN")
# pallindrome("CURSOR")

# LIST DS

# a=[12,13,14,15,16,32.4,True]

# print(a[4])
# print(a[0:5])
# for i in range(0,len(a)):
#     print(a[i])

# for i in a:
#     print(i)

# l=[1,2,4,5]

# l.append(6)
# print(l)

# l.insert(2,4)
# print (l)

# l.remove(2)
# print(l)

# l.pop(1)
# print(l)

# print positive and negative values of a list

# l=[1,2,3,45,-3,-5,-7]

# print("positive numbers are:-")
# for i in l:
#     if i >= 0:
#         print(i)

# print("negative numbers are:-")
# for i in  l:
#      if i<0:
#          print(i)

# 2.mean of list element

# l=[2,4,6,74,4]
# sum=0

# for i in l:
#     sum = sum+i
# print(sum/len(l))

# find the greatest value in list and its index

# l=[356,673,748,846,756]

# largest=l[0]
# index=0
# for i in range(len(l)):
#     if l[i]>largest:
#         largest=l[i]
#         index=i
# print(f"your largest number is {largest} at {index}")     


#find secondl  largest number
# l=[12,14,16,19,17]

# largest=l[0]
# sec_largest=l[0]

# for i in l:
#     if i>largest:
#         sec_largest= largest
#         largest=i
#     elif i > sec_largest:
#         sec_largest= i    
# print(sec_largest,largest)   

# check if list  is sorted or not

# a=[11,12,13,14,15]

# for i in range(len(a)-1):
#     if a[i]<a[i+1]:
#         continue
#     else:
#         print("your list is not sorted")
#         break
# else:
#     print("list is sorted")    

# TUPLE
# not mutable , alllow duplicate, oederes , allow heterogeneous 

# a=(1,2,3,4,5,5,5,5,"hello")

# index=a.index("hello")
# print(index)

# count=a.count(5)
# print(count)

# tuple unpacking
# a,b,c,d=(1,2,3,4)  

# print(b)

# set
# mutable , dont allow duplicate , unordered , semi-heterogeneous

# s={2,3,5,4,1}

# for i in s:
#     print(i)

# set methods
# a={2,3,4,5,6}
# a.remove(3)
# print(a)

# a.pop()
# print(a)


# a={1,2,3,4,5}
# b={3,4,7,8,9}
# s=a.union(b)
# s=a|b
# s=a&b
# s=a.difference(b)
# s=a-b
# s=a^b symmetric difference
# print(s)


#DICTIONARY
# d={}
# mutable(only values are changeable),key are unique and values can be repeatable(allow duplicate),ordered(access through keys),heterogeneous

# d={10:100,20:200,30:300,40:400}
# print(d[10])#updating
# 

# d.update({50:500})  #creating

# del d[30] #deleting
# print(d)

# traversing on dictionary
# we can access index as well as values in dict

# d={10:100,20:200,30:300,40:400}
# for i in d:
    # print (i)
    # print(d[i])

# help(dict)

# merging two dict
# d1={10:100,20:200,30:300}
# d2={40:400,50:500,60:600}

# for i in d2:
#     d1[i]=d2[i]
# print(d1)    

# 

# a=[1,1,1,1,2,2,2,3,3,3,3,4,4,6,7,8]

# d={}
# for i in a:
#     if i in d.keys():
#         d[i]+=1
#     else:
#         d[i]=1    
# print(d)

# d1={10:100,20:200,40:300}
# d2={40:400,50:500,60:600}
# for i in d2:
#   if i in d1.keys():
#     d1[i]+=d2[i]
#   else:
#     d1[i]=d2[i]
# print(d1)    

# exception handling

# a=int(input("tell your number:"))

# try:
#     print(10/a)
# except Exception as err:
#     print(f"sorry there is an err as {err}")    
# print("ok i have done the division")

# a=int(input("tell your number:"))

# try:
#     print(10/a)
# except Exception as err:
#     print(f"sorry there is an err as {err}") 
# else:
#     print("good ther is no exception")


# print("ok i have done the division")


# a=int(input("tell your number:"))

# try:
#     print(10/a)
# except Exception as err:
#     print(f"sorry there is an err as {err}") 
# else:
#     print("good ther is no exception")
# finally:
#     print("i will run no matter what")

# print("ok i have done the division")


# FILE HANDLING
# open()

# p=open(r"C:\Users\Archana singh\Downloads\wine.csv")
# print(p.read())

# r=open("superman.txt","a")
# r.write(" and i am appending something")
# r.close()


#9.06.2026
#functions
#keyword argument
# def info(name , gender , age , address):
#     print(name)
#     print(gender)
#     print(age)
#     print(address)
# info(name="mukesh",gender="m",age=52,address="bhopal")    

#check if a number is pallindrome or not using keyword argument

# def pallindrome(num):
#     copy=num
#     rev=0
#     while num>0:
#         last=num%10
#         rev=rev*10+last
#         num=num//10
#     if copy==num:   
#         print(f"{copy} is a pallindrome number") 
#     else:
#         print(f"{copy} is not pallindrome")
# pallindrome(num=1331)            
# def display(num):
#     if num>10:
#         return
#     print(num)
#     display(num+1)  #function calling itself
# display(1)    
