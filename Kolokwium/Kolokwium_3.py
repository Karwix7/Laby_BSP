n = int(input())
suma = 0
ilosc = 0
while n != -1:
    suma += n
    ilosc += 1
    n = int(input())
print("Suma: " + str(suma))
print("Liczba wartości: " +str(ilosc))