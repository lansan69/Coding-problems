#You're given n and x
#You gotta search array of size n such that
#a_1 xor a_2  ... xor a_n = x
#minimize sum of elements

for _ in range(int(input())):
    n,x = map(int, input().split())
    bin_n = bin(x)[2:]
    sum = 0
    for e in bin_n:
        if e == '1':
            sum+=1
    if sum >= n:
        print(x)
    elif (n-sum)%2 == 0:
        print(x + n-sum)
    elif sum>1:
        print(x+ n-sum+1)
    elif sum == 0 and n==1:
        print("-1")
    else:
        #the element is represented with just 1 bit active
        #the amount of numbers to add is odd
        if x==1 or x==0:
            print(5+(n-2))
        else:
            print(x+n)
#e
#n=3, k=6
#6 -> 110
#110 xor 1 xor 1
#111 xor 1
#110
#-> 6 + 1 + 1 = 8

#n=6, k=1
#1 -> 0001
#11 xor 10 xor 1 xor 1 xor 1 xor 1
#01 xor 1 xor 1 xor 1 xor 1
#00 xor 1 xor 1 xor 1
#01 xor 1 xor 1
#00 xor 1
#01
#3 + 2 + 1 + 1 + 1 + 1 -> 9

#n=6, k=4
#6 -> 110
# 111 xor 1 xor 1 xor 1
# 110 xor 1 xor 1
# 111 xor 1
# 110 -> 6 + 1 + 1 + 1 +1

#n=2, x=0
#0 -> 0000
#1 xor 1 
#0
# 1 + 1 = 2

#n=5, x=0
#1 xor 1 xor 1 xor 1 xor 1
#11 xor 10 xor 1 xor 1 xor 1
#01 xor 1 xor 1 xor 1
#0 xor 1 xor 1 
#1 xor 1
#0