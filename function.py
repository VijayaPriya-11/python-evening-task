# a=10
# b=30
# print(a+b)

# def addNumbers(a,b):
#     result=a+b
#     return result
#     a+b+2


# print(addNumbers(5,2))

# #get list from function and position


# def nnoValues(*num):
#     print(type(num))
#     return sum(num)


# print(nnoValues(5,2,3))

# print(nnoValues(5,2,3,5))


# def keyword_aruguments(**kwargs):
    
#     for key,value in kwargs.items():
#         print(f"{key}-{value}")


# keyword_aruguments(name='abc',age=10,course='mca',place='mettur')



#default methods in functions
# sqr=lambda x: x**2  #is used to write

# print(sqr(6))

# def square(num):
#     res=num**2
#     return res
# print(square(2))

square=lambda x,y:x+y
print(square(2,3))



#map

# print(map(lambda x: x+2,[1,2,3,4,5]))

# print(list(map(lambda x: x+2,[1,2,3,4,5])))


# # map with function

# def numbvalue(x):
#     return x**3


# print(list(map(numbvalue,[1,2,3,4,5])))


# #filter
# print(list(filter(lambda x: x>2,[1,2,3,4,5])))

