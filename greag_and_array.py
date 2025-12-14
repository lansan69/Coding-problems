#Greg and array
#url: https://codeforces.com/contest/295/problem/A

n,m,k = list(map(int,input().split()))


a=list(map(int,input().split()))

l,r,d = [], [], []
x,y = [],[]

for _ in range(m):
    inp = input().split()
    l.append(int(inp[0]))
    r.append(int(inp[1]))
    d.append(int(inp[2]))

for _ in range(k):
    inp = input().split()
    x.append(int(inp[0]))
    y.append(int(inp[1]))

n_ops = [0]*m
for i in range(len(x)):
    n_ops[x[i]-1] += 1
    if y[i]<m:
        n_ops[y[i]] -= 1

aux=1
while aux < m:
    n_ops[aux]+=n_ops[aux-1]
    aux+=1

a_aux = [0]*n
for i in range(m):
    if n_ops[i]!=0:
        a_aux[l[i]-1] += n_ops[i]*d[i]
        if r[i] < n:
            a_aux[r[i]] -= n_ops[i]*d[i]

aux=1
while aux < n:
    a_aux[aux]+=a_aux[aux-1]
    aux+=1

for i in range(n):
    a[i] = str(a[i]+a_aux[i])

print(" ".join(a))