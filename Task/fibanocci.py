# n=int(input('Enter num:'))
# a=0
# b=1
# print(a)
# for i in range(n):
#     print(b)
#     c=a+b
#     a=b
#     b=c


n=int(input('Enter num:'))
l=[0,1]
for i in range(2,n+1):
    a=l[i-1]+l[i-2]
    print(a)
    l.append(a)
print(l)

n=int(input('Enter num:'))
a=0
b=1
list=[]
for i in range(n):
    if a<=b:
        list.append(a)
        a=a+b
    else:
        list.append(b)
        b=a+b
print(list)





