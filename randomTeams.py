import math
n,m = map(int, input().split())

# Combination = n! / (m! * (n-m)!)
# since m = 2 in all cases, we can simplify it to:
# Combination = n! / (2 * (n-2)!) = n * (n-1) / 2

#for the maximum
max_n = n-(m-1) 

max_n_combination = (max_n*(max_n-1))//2


#for the minimum
if n%m == 0:
    min_n = n//m
    min_n_combination = m*(min_n*(min_n-1))//2
else:
    min_n = n//m
    rest = n%m
    min_n_combination = (m-rest)*(min_n*(min_n-1))//2 + rest*((min_n+1)*(min_n))//2
    
print(min_n_combination, max_n_combination)