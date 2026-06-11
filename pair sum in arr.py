n=int(input())
a=list(map(int,input().split()))
print(a)
t=int(input())
for i  in range(len(a)):
    for j in range(len(a)):
        if a[i]+a[j]==t:
            print(a[i],a[j])
            break