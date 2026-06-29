#Data structures

#1.LIST
"""denoted by =>[]"""
#1.heterogeneous data structure
#2.mutable
#3.allow dupicates
#4.list is ordered


#l=[] empty list
# l=[10,20,30,40,50]
# print(l)
# print(type(l))
#item wise loop
# for i in l:
    # print(i)

#index wise loop
#  for i in range(len(l)):
    # print(l[i])
    # print(i,l[i])
l=[1,34,56,76,43,22]
# for i in l:
#   if i>15:
#    print(i)

# for i in range(len(l)):
#     if l[i]>15:
#         print(i)

#sum all the element of list
# l=[10,20,30,40,50]
# sum=0
# for i in l:
#     sum+=i

# print(sum)

#slicing
#[start,stop,steps]
l=[10,20,30,40,50]
# print(l[1:4])

#methods in list
#1.append -> adding element at the last of list
# l=[10,20,30,40,50]
# l.append(80)
# print(l)

#2.extend()
# l1=[10,20,30,40,50]
# l2=[60,70,80]
# l1.extend(l2)
# print(l1)

#3. .insert
l1=[10,20,30,40,50,60]
# 
#4. .pop(index)
# l1.pop(1)
# print(l1)

#5. .remove(value)->agar duplicate values hai to first occurence remove hoga
# l1.remove(40)
# print(l1)

#6. len() ->prints length of list
# print(len(l1))

#q1.accept list element and reprint it-> part1=accept element
# n=int(input("enter the size of the list: "))
# l=[]
# for i in range(n):
#     element=input(f"enter element for {i} your list:")
#     l.append(element)
# print(l)    

#Q2. print list in reverse order withput using slicing
# l=[10,20,30,40,50]
# reverse=[]
# for i in range (len(l)-1,-1,-1):
#     reverse.append(l[i])
# print(reverse)  
# 
#   

    

#Q3.number is positive oe negative

# l=[10,-9,20,30,-12,-15]
# positive=[]
# negative=[]
# for i in l:
#     if i<0:
#         negative.append(i)
#     else:
#         positive.append(i)   
# print(positive)
# print(negative)         

#Q4.bubble sort
# l=[10,2,3,5,7,9]
# for i in range (len(l)):
#     for j in range (i+1,len(l)):
#         # print(l[i],l[j])
#         if l[i]>l[j]:
#             l[i],l[j]=l[j],l[i]
# print(l)

# print("hello world /n "*5) 
# for i in range(5):
    # print("hello world")

#largest element of the list
# l=[10,20,30,40,56]
# largest=l[0]
# for i in l:
#     if i>largest:
#         largest=i
# print(largest)     
# 
# max=l[0]
# index=0
# for i in range (len(l)):
#     if l[i]>max  :
#         max=l[i] 
#         index=i
# print(f"the largest number is {max} at index {index}")        

#Q5.average
# l=[1,5,6,8,9]
# sum=0
# for i in range(len(l)):
#     sum+=l[i]
# print(sum)    
# print(sum/len(l))    

#Q6.second largest number
# l=[10,20,30,40,50,45]
# largest=l[0]
# sec_largest=largest
# l_index=0
# s_index=0
# for i in range (len(l)):
#     if l[i]>largest:
        
#         sec_largest=largest
#         largest=l[i]

#         s_index=l_index
#         l_index=i

#     elif l[i]>sec_largest:
#         sec_largest=l[i]
    
# print(largest,sec_largest)    
# print(l_index,s_index)

#7 list is pallindrome or not
# l=[1,2,2,1]
# rev_l=[]
# for i in range(len(l)-1,-1,-1):
#     rev_l.append(l[i])
# if l==rev_l:
#     print("list is pallindrome")
# else:
#     print("list is not pallindrome") 
#  
# l=[1,2,2,1]

# for i in range(len(l)):
#     if l[i]!=l[len(l)-1-i]:
#        print("not pallindrome")
#        break
# else:
#     print("pallindrome")           


#ENUMERATE
# index ke sath unki values bhi dega.

# l=[10,20,30,40,50]
# for index,value in enumerate(l):
#     print(index+1,value)



#print common element in a new list
# l=[1,2,3,4,5]
# l2=[1,3,4,5,6]
# new_l=[]
# for i in l:
#     for j in l2:
#         if i==j:
#             new_l.append(i)
# print(new_l)            


#Q you have a list [1,2,3,4,5] and you have a variable k=2 and you just have to rotate the list by k ekements

# l=[1,2,3,4,5]
# k=2
# for i in range(k):
#     last=l[-1]

#     for j in range(len(l)-1,0,-1):
#         l[j]=l[j-1]
#     l[0]=last     
# print(l)

l=[1,1,1,2,2,3,3,4,4,5,5,6]
d={}
for i in l:
    if i not in d: #1 not in d
        d[i]=1
    else:
        d[i]+=1
print(d)       