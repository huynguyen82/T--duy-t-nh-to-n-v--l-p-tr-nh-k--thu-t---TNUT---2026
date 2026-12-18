"""Bai 2.1 - Khoi luong thanh thep tron m = rho*pi*d^2*L/4, rho = 7850 kg/m3.

Dau vao : d (mm, > 0), L (m, > 0) - nhap tu ban phim.
Dau ra  : khoi luong (kg, 2 chu so thap phan).
Chay    : python Chuong2_Bai2.1.py
"""


import math

KHOI_LUONG_RIENG_THEP = 7850          # kg/m3 (hang so, viet hoa)

d_mm = float(input('Duong kinh d (mm): '))
l_m = float(input('Chieu dai L (m): '))

d_m = d_mm / 1000                     # DOI DON VI: mm -> m, dung phep chia /
m = KHOI_LUONG_RIENG_THEP * math.pi * d_m ** 2 * l_m / 4

print(f'Khoi luong thanh thep: {m:.2f} kg')
