def czy_parzysta(liczba):
    if liczba %2 == 0:
        return True
    if liczba %2 != 0:
        return False
liczba = int(input())
print("Parzysta: " + str(czy_parzysta(liczba)))
