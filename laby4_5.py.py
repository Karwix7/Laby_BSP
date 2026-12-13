l = []
a = -1
dlugosc = int(input())
for i in range (dlugosc):
    m = int(input())
    l.append(m)
top = l[0]
for i in range(dlugosc-1):
    a += 1
    b = l[a]
    if top <= b:
        top = b
print("największa: " + str(top))