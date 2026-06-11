# n=int(input())
# a=list(map(int,input().split()))
# k=int(input())
# for i in a:
#     if k in a:
#         print("found")
#         break
#     else:
#         print("not found")
#         break


n=int(input())
a=list(map(int,input().split()))
k=int(input())
print(a)
print(k)
for i in a:
    if i==k:
        print("found")
      
    else:
        print("not found")
        