n=int(input())
a=list(map(int,input().split()))
s=[]
for i in a:
    if i not in s:
        print(i,a.count(i))
        s.append(i)