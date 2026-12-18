"""Bai 2.9 - Bang cong suat P = U*I*cos(phi), I = 1..10 A, cos = 0.80/0.85/0.90.

Dau vao : U (V, > 0) - nhap tu ban phim.
Dau ra  : bang 10 dong, 4 cot thang hang, dau phan cach hang nghin.
Chay    : python Chuong2_Bai2.9.py
"""


u = float(input('Dien ap U (V): '))
print(f"{'I (A)':>6}{'cos=0.80 (W)':>16}{'cos=0.85 (W)':>16}{'cos=0.90 (W)':>16}")
print('-' * 54)
for i in range(1, 11):                # I = 1, 2, ..., 10 (can tren 11 khong lay)
    print(f'{i:>6}{u * i * 0.80:>16,.2f}{u * i * 0.85:>16,.2f}{u * i * 0.90:>16,.2f}')
