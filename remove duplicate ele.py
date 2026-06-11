n=int(input())
a=list(map(int,input().split()))
s=[]
for i in a:
    if i not in s:
        print(i,end="")
        s.append(i)
    else :
        print(i)                       #a=list(set(a))
    #                     #print(a)