studenci = int(input())
l = []
suma = 0
for i in range(studenci):
    b = 0
    while b == 0:
        n = int(input())
        if n >= 0 and n <= 100:
            l.append(n)
            b += 1
        else:
            print("Niepoprawny wynik")
            b = 0
p = int(input())
ponizej = 0
a = -1
for i in range(studenci):
        a += 1
        m = l[a]
        if m < p:
            suma += m
            ponizej += 1
    
print("Wyniki: "+ str(l))
print("Poniżej progu: " +str(ponizej))
print("Suma poniżej progu: " +str(suma))
