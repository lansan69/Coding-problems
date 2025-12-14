#Problem: D: creating a schedule
# #url: https://codeforces.com/contest/2111/problem/D
# 
# 

for _ in range(int(input())):
    n,m = list(map(int, input().split()))
    a = list(map(int, input().split()))
    a.sort()
    a = list(map(str,a))

    j=0
    for i in range(n):
        if i%2 == 0 and i>0:
            a.pop()
            j+=1
        
        if i%2 == 0:
            print(a[j] + " " + a[-1] + " " + a[j] + " " + a[-1] + " " + a[j] + " " + a[-1])
        else: 
            print(a[-1] + " " + a[j] + " " + a[-1] + " " + a[j] + " " + a[-1] + " " + a[j])   