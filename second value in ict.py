a = {
    "anjan": 79,
    "batista": 61,
    "john": 89,
    "roman": 95
}
c=float('inf')
b=0
p=""
h={
}
for i,j in a.items():
    if j<c:
        c=j
        p=i
        b=c
h[p]=b
v=""
d=float('inf')
for i,j in a.items():
    if j<c:
        d=c
        c=j
        v=i
    elif j<d and j>c:
        d=j
        v=i
h[v]=d
print(h)