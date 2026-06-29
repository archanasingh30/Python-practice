#largest number
# nums=[23,45,12,89,34]
# largest=nums[0]
# for i in range (len(nums)):
#     if nums[i]>largest:
#         largest=nums[i]
# print(largest) 

#smallest number
# nums=[23,45,12,89,34]
# smallest=nums[0]
# for i in range (len(nums)):
#     if nums[i]<smallest:
#         smallest=nums[i]
# print(smallest)

#count even and odd number
# nums=[1,2,3,4,5,6,7,8]
# even=0
# odd=0
# for i in range(len(nums)):
#     if nums[i]%2==0:
#         even+=1
#     else:
#         odd+=1
# print("Even = ",even)
# print("Odd = ",odd)            

#sum of all element
# nums=[1,2,3,4,5]
# sum=0
# for i in range (len(nums)):
#     sum+=nums[i]
# print(sum)     

#reverse a number
# num=int(input("tell your number:-"))
# print(str(num)[::-1])

# num=1234
# reverse=0

# while num>0:
#     digit=num%10
#     reverse=reverse*10+digit
#     num=num//10

# print(reverse)    

#string operation

#count vowels
# name="archana"
# vowel=0
# for ch in name:
#     if ch in "aeiouAEIOU":
#         vowel+=1
# print(vowel)        

# for i in range(1,50):
#     if i%2==0:
#         print(i)

# n=10
# sum=0
# for i in range(1,n+1):
#     sum+=i
# print(sum)    

#factorial using function

# def factorial(n):
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#     return fact
# num=int(input("enter a number:"))
# print("factorial=",factorial(num))    

#multiplication tsble
# num=int(input("enter a number:"))
# for i in range(1,11):
#     product=num*i
#     print(f"{num}*{i}={product}")

#count the digit of the number
# n=123455486
# count=0
# while n>0:
#     n=n//10
#     count+=1
# print(count)    

#sum of the digit of number
# n=12345
# sum=0
# while n>0:
#     digit=n%10
#     sum=sum+digit
#     n=n//10
# print(sum)

#factors
# n=int(input("enter a number:"))
# for i in range(1,n):
#     if n%i==0:
#         print(i)

#check a number is prime or not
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
# count=0
# for i in range(1,n+1):
#     if n%i==0:
#         count+=1
# if count==2:
#     print("no is prime")
# else:
#     print("no is not prime")    
        

# for n in range(1,101):
#   count=0
#   total=0
#   for i in range(1,n+1):
#     if n%i==0:
#       count+=1
#   if count==2:
#     print(n)  

# s="Archana"
# count=0
# for ch in s:
#     if ch in "aeiouAEIOU":
#         count+=1
# print(count)        

# def factorial(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return n*factorial(n-1)
# print(factorial(5))    


#Input a number and print its reverse.
# n=int(input("enter a numberr:"))
# rev=0
# while n>0:
#     digit=n%10
#     rev=rev*10+digit
#     n=n//10
# print(rev)  
    
#    Input a number and print its reverse.
# Input a number and check if it is palindrome.
# Input a number and check if it is Armstrong.
# Find factorial of 6.
# Print prime numbers from 1 to 50.
# Write a function to find the sum of digits of a number.
# Print this pattern: 

# n=int(input("enter a number:"))
# # original=n
# rev=0
# while n>0:
#     digit=n%10
#     rev=rev*10+digit
#     n=n//10
# if n==rev:
#     print("pallinfrome")
# else:
#     print("not palindrome")    


# n=int(input("enter your number:"))
# original=n
# count=len(str(n))
# total=0
# while n>0:
#     digit=n%10
#     total=total+digit**count
#     n=n//10

# if original==total:
#     print("armstrong number")
# else:
    # print("not a armstrong number")    


# fact=1
# for i in range(1,7):
#     fact=fact*i
# print(fact)    

# n=int(input("enter a number:"))
# def factorial(n):
#     if n==1 or n==0:
#         return 1
#     else:
#         return n*factorial(n-1)
# print(factorial(n))
# 
#         
# total=0
# for n in range(1,51):
#     count=0
#     for i in range(1,n+1):
#       if n%i==0:
#         count+=1
#     if count==2:
#       print(n)
#       total+=1
# print("total=",total)      
      
      
# def sum_of_digits(n):
#     total = 0

#     while n > 0:
#         digit = n % 10
#         total += digit
#         n = n // 10

#     return total
# print (sum_of_digits(1345))

n=12345678
even=0
odd=0
while n>0:
    digit=n%10
    if digit%2==0:
        even+=1
    else:
        odd+=1
    n=n//10     
print("even=",even)
print("odd=",odd)           
      



        
        
