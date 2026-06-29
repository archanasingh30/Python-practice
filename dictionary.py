#DICTIONARY
#{}->USES CURLY BRACKETS
"""
=>key-value pairs

=>we can create our own index values.
=>values can be duplicate but keys can not be duplicate
=>it is heterogeneous
=>it allow mutability
=>ordered
=>it allow list inside it

"""

# d={1:19,2:20,3:30,4:40}
# print(d[3])

#creating a new key and assinging its value
# d[5]=50  #item assignment
# print(d)

"""d={'a':10,"b":20,"c":30,"d":40,"e":100}
d['e']=50 #old value at key 'e' will be overwrite
print(d)"""

# info={"name":"archana","age":20,"marks":98.99,"present":True}
# info['age']=25
# print(info)

#methods in dict
# 1. .values()
info={"name":"archana","age":20,"marks":98.99,"present":True}
# print(info.values())
#2. .keys()
# print(info.keys())

#3. .items()
# print(info.items())

#4. .pop()
#it accepts key and will remov keys and values
# info.pop("name")
# print(info)

#5. traversing
# for i in info:  #i->keys
#     print(i,info[i]) #info[i]->values


# #6. for traversing on values only
# for i in info.values()  :
#     print(i)  

#7. .get()
# d={"a":10,"b":20,"c":30}
# print(d.get('d'))  #it gives you value of a key and if key is not present in dict it gives you none. None is also a datatype of python
# print(d.get('a'))

#8. .update()
# d={"a":100,"b":200,"c":300}
# d.update({"c":500})
# print(d)


#9. .clear() -->removes all element
# d.clear()
# print(d)

#QUESTIONS
#1.We have two list and make list1 as keys and list2 as values.
# l1=["a","b","c","d"]
# l2=[10,20,30,40]
# d={}
# for i in range(len(l1)):
#         d[l1[i]]=l2[i]
# print(d)     
# 
#2.you have a list make the indices as the keys and elements present on those indices as values.
#   
# l=[10,20,30,40,50]
# d={}
# for i in range(len(l)):
#     d[i]=l[i]
# print(d)    

#3. merge dictionaries
d1={"a":10,"b":20}
d2={"c":30,"d":40}
# for i in d2:
#     if i not in d1:
#         d1[i]=d2[i]
# print(d1)   

# d1.update(d2)
# print(d1)

#4. Frequency count
l=[1,1,1,2,2,2,2,5,5,5,7,7,7]
d={}
for i in l:
    if i not in d: #1 not in d
        d[i]=1
    else:
        d[i]+=1
print(d)            