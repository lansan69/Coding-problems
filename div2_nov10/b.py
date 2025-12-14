#Siga ta Kymata

for _ in range(int(input())):
    n = int(input())
    a = list(map(int,input().split()))
    min_a, max_a = n-1,n-1

    for i in range(n-1):
        if a[i] <= a[min_a]:
            min_a = i
        if a[i]>= a[max_a]:
            max_a = i

    s = input()
    
    if s[0] == '1' or s[n-1] == '1':
        print("-1")
    elif s[max_a] == '1' or s[min_a] == '1':
        print("-1")
    else:
        max_a+=1
        min_a+=1
        print("5")
        print(1,min_a)
        print(1, max_a)
        print(min_a, n)
        print(max_a, n)
        print(min(min_a,max_a), max(min_a,max_a))