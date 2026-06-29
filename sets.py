#SETS
"""
=> denoted by {},set()
=> do not allow duplicate values 
=> indexing not allowed or unordered
=> set is heterogenous except boolean
=> set is mutable

"""

# s={}
# print(type(s))

# s={1,2,3,4,5,6}
# print(s)
# print(type(s))

# s={1,1,2,2,3,4,5}
# print(s)
# print(s[4])  #not subscriptable

# s={"hello",3.14,1,True}
# print(s)


#METHODS IN SETS
s={1,11,2,3,3,2,2,4,5,6}
#1.add a new value in set
# s.add(90)
# s.update([10,3,4,9,5])  #adding multiple value inside set
# print(s)


#2.Removing an elemment from the set
#=>.remove(element)
# s.remove(1)
# s.discard(6) #if value does not exist then it return the exact set without any error
# print(s)
# s.clear()
# print(s)

#Advanced Methods in sets
"""
1.union->sare elements mil jate hai between your sets
2.intersetion->dono set ke bich mai jo common values
3.difference->s1 me ho par s2 me na ho
4.symmetric difference->common element ko chod ke sare element la do
"""
# s1={1,2,3,4,5}
# s2={1,2,6,7,8}
# print(s1.union(s2))
# print(s1.intersection(s2))
# print(f"difference of set1 and set2 {s1.difference(s2)}")
# print(s2.difference(s1))
# print(f"symmetric difference between set1 and set2 {s1.symmetric_difference(s2)}")

#Q.
l=[1,2,1,2,1,3,3,3,4,5,6,7]
s=set()
for i in l:
   s.add(i)
print(s)        
#pallindrome
#prime no
#factors using function
