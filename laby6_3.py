import math
import numpy as np
def wektor_do_celu(pozycja, cel):
    return (cel - pozycja).tolist()
x = float(input())
y = float(input())
celx = float(input())
cely = float(input())
wektor1 = np.array([x+celx, y+cely], dtype=float)
wektor2 = np.array([celx, cely], dtype=float)
pozycja = np.array([x, y], dtype=float)
cel = np.array([celx, cely], dtype=float)
print("Wektor: " +str(wektor_do_celu(pozycja, cel)))
print("Długość: " +str(np.linalg.norm(cel-pozycja)))