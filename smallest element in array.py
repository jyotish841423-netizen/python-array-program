n=int(input("enter a number: "))
a=list(map(int,input().split()))
s=a[0]
for i in a:
    if i<s:
        s=i
print(s)
