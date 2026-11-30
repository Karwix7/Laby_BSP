ni = int(input())
suma = 0
lista = []
if ni != 0:
    for i in range(ni):
        a = int(input())
        lista.append(a)
    for liczba in lista:
        suma = suma + lista[i]
print("suma: " +str(suma))
print("średnia: "+ str(suma / ni))