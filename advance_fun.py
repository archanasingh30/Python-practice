#Some advance function
"""
*args->accepts arguments in form of tuple.

"""

# def add(*a):
#     sum=0
#     print(a)
#     for i in a:
#         print(i)
#         sum+=i
#     return sum    
# print(add(10,20,30))    
"""
**kwargs->accepts and returns dictionary data
"""
"""def info(**details):
    for key,value in details.items():
        print(key,value)
    # print(details.keys())
    print(details)
info(name="archu",age=20,gender="female") #keyword arguments  
 
"""
#lambda function
# add=lambda a,b: a+b
# print(add(10,20))

#make a lambda function which accepts two variables a and b but give output as a^b(2^2)

square=lambda a,b:a**b
print(square(2,2))