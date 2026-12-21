import math
import numpy as np
def odleglosc_math(pozycja, cel):
    return math.sqrt((x - celx)**2 +  (y - cely)**2)
def odleglosc_numpy(pozycja, cel):
    return np.linalg.norm(cel - pozycja)
x = float(input())
y = float(input())
celx = float(input())
cely = float(input())
pozycja = np.array([x, y], dtype=float)
cel = np.array([celx, cely], dtype=float)
print(odleglosc_math(pozycja, cel))
print(odleglosc_numpy(pozycja, cel))
