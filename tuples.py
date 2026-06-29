#TUPLES
"""
1.()->empty tuples
2.=>ordered
3.=>tuples are heterogeneous
4.=>not mutable
5.=>tuples can have duplicate values
6.=>as there is indexing , slicing is allowed

"""

# t=(1,2,3,4,5)
# print(t[4])  #ordered

# t1=(1,1,1,3.14,True,"hello") #heterogeneous and allow duplicacy
# print(t1)
# # t1[2]=10 #immutability

# a=1,2,3,4
# print(a)
# print(type(a))

# a=(1,2,3,4,5,6,7,8)
# print(a[1:7])

a=(1,1,1,2,3,4,5,6,7,8)
print(a.count(1))   #.count() will count the no of occurrence of any value 

print(a.index(1)) #first occurence index