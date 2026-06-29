#recursion

# def display(num):
#     if num>0:
#         return
#     print(num)
#     display(num+1)  #function calling itself
# display(1)    

# def display(num):
#     if num<10:
#         return
#     print(num)
#     display(num-1)  #function calling itself
# display(10)    

def display(num):
    if num>10:
        return
    print(num)
    display(num+1)  #function calling itself
display(1)    