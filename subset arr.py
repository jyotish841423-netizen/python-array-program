# n=int(input())
# a=list(map(int,input().split()))
# n1=int(input())
# b=list(map(int,input().split()))
# for i in b:
#     if i in a:
#         print("subset")
#         break
#     else:
#         print("not subset")

n=int(input())
a=list(map(int,input().split()))
n1=int(input())
b=list(map(int,input().split()))
print(a)
print(b)
f=True
for i in a:
    if i in b:
        pass
    else:
        f = False
        break
if f == True:
    print("subset")
else:
    print("not subset")
    