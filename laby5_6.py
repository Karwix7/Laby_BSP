def suma_liczb(liczby):
    suma = 0
    for liczba in liczby:
        suma = suma + liczba
    return suma
n = int(input())
lista = []
for i in range(n):
    if n != 0:
            a = int(input())
            lista.append(a)
print (f"suma: { suma_liczb(lista)}")