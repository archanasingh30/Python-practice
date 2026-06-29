#1.print string in reverse , its length, in upperrcase , lowercase and copy into another string

# name="archana"
# print(name[::-1])  #reverse string

# print(len(name))
# print(name.upper())
# print(name.lower())
# copied=name
# print(copied)

#2.count vowels fron given string

# str="dbaeiohnsbfyn"
# count=0
# vowel="aeiouAEIOU"

# for char in str:
#     if char in vowel:
#         count+=1
# print(count)        

#3. check string is pallindrome or not      

# name="maam"
# rev=name[::-1]
# if name==rev:
#     print("string is pallindrome")
# else:
#     print('string is not pallindrome')   

#4.comparing two strings without using inbuilt function
fruit1="mango"
fruit2="apple"

if fruit1[ch]==fruit2[ch]:
    print("string matched")
else:
    print("string does not match")    


# 5.arrange string characters such that lowercase letters should come first

# s = "PyNaTive"

# lower = ""
# upper = ""

# for ch in s:
#     if ch.islower():
#         lower += ch
#     else:
#         upper += ch

# result = lower + upper

# print(result)

# n=5
# value=1
# for i in range (1,11):
#     value=n*i
#     print(f"{n}*{i}={value}")    

#count all letters,digits , and special symbols from a given string
# str1="P@#yn26at^&i5ve"
# char=0
# digits=0

# symbols=0
# for ch in str1:
#     if ch.isalpha():
#         char+=1
#     elif ch.isdigit():
#         digits+=1
#     else:
#         symbols+=1
# print("char:",char)
# print("digits:",digits)
# print("symbols:",symbols) 

#compare two strings without using inbuilt functions
