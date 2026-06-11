# n=int(input())
# a=list(map(int,input().split()))
# print(a)
# for i in range(len(a)):
#     if i>sum(a[i:]):
#         print(i)
#         pass
n=int(input())
a=list(map(int,input().split()))
print(a)
for i in range(len(a)):
    if a[i]== max(a[i:]):
        print(a[i],end=" ")
    