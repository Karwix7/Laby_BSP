n = int(input())
l = []
for i in range(n):
    ilosc = int(input())
    l.append(ilosc)
minimum = l[0]
indek = -1
for i in range(n):
    a = l[i]
    indek += 1 
    if minimum > a:
        minimum = a
        indeks = indek
print("Najmniejsza: " + str(minimum))
print("Indeks: " + str(indeks))