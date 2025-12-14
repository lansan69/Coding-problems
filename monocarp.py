for _ in range(int(input())):
    n,k = map(int, input().split())
    a = list(map(int,input().split()))
    a.sort()
    
    max_sum = 0
    j = 0
    for i in range(n):
        j=max(i,j) #Assure j is at leas i
        while j+1<n and a[j+1]-a[j]<=1 and a[j+1]-a[i]<k:
            j+=1
        max_sum=max(max_sum, j-i+1)
    print(max_sum)
