n = int(input())
lista1 = []
lista2 = []
for i in range(n):
            b = int(input())
            lista1.append(b)
            if b > 0:
                   lista2.append(b)
print("Dodatnie: " +str(lista2))
print("Liczba dodatnich: " +str(len(lista2)))