#gerald is into art
#url: https://codeforces.com/contest/560/problem/B

original = list(map(int,input().split()))
first = list(map(int,input().split()))
second = list(map(int,input().split()))

original.sort()
first.sort()
second.sort()

a,b = original
a1,b1 = first
a2,b2 = second

rectangles = []

rectangles.append([max(a1,a2), b1+b2])
rectangles.append([a1+a2, max(b1,b2)])
rectangles.append([a1+b2, max(b1,a2)])
rectangles.append([a2+b1, max(b2,a1)])

for e in rectangles:
    e.sort()

res = "NO"
for e in rectangles:
    if e[0] <= a and e[1]<= b:
        res = "YES"
        break

print(res)