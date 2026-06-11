# n=int(input())
# a=list(map(int,input().split()))
# n=len(a)+1
# p=n*(n+1)//2
# s=sum(a)
# r=p-s
# print(r)

n=int(input())
a=list(map(int,input().split()))
print(a)
b=len(a)-1
for i in range(1,b+1):
    if i  not in a:
        print(i)