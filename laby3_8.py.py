proby = 3
n = 1
suma = 0
liczba = 0
while n > 0:
    liczba += 1
    while proby > 0:
        odp = int(input())
        p = liczba * liczba
        if odp == p:
            print("Poprawna odpowiedź")
            proby = -1
            suma += 1
        else:
            proby -= 1
            print ("błędna odpowiedź")
#            print("proby: " + str(proby))
    else:
        if proby == 0:
            n -= 1
    proby = 3
print("poprawnie rozwiązane: " + str(suma))