"""Bai 2.7 - So sanh so thuc theo ba tieu chi: ==, sai so tuyet doi, isclose.

Dau ra  : bang ket qua cho 4 cap (a, b) cua de bai.
Chay    : python Chuong2_Bai2.7.py
"""


import math

print(f"{'Ca':>2} | {'a':>8} | {'b':>6} | {'==':>5} | {'tuyet doi':>9} | {'isclose':>7}")

a = 0.1+0.2
b = 0.3
print(f' 1 |  0.1+0.2 |    0.3 | {str(a == b):>5} | {str(abs(a - b) < 1e-9):>9} | {str(math.isclose(a, b)):>7}')

a = 1e9
b = 1e9+1
print(f' 2 |      1e9 |  1e9+1 | {str(a == b):>5} | {str(abs(a - b) < 1e-9):>9} | {str(math.isclose(a, b)):>7}')

a = 1e-10
b = 0.0
print(f' 3 |    1e-10 |    0.0 | {str(a == b):>5} | {str(abs(a - b) < 1e-9):>9} | {str(math.isclose(a, b)):>7}')

a = 2.0
b = 2.0
print(f' 4 |      2.0 |    2.0 | {str(a == b):>5} | {str(abs(a - b) < 1e-9):>9} | {str(math.isclose(a, b)):>7}')
