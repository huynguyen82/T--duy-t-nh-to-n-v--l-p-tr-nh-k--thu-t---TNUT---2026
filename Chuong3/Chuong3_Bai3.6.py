"""Bai 3.6 - Tien cong leo bo Empire State: tong 1 + 2 + 4 + ... (n tang).

Dau vao : so tang n - nhap tu ban phim.
Dau ra  : tong tien cong (xu) va (do la); n = 102 -> 2**102 - 1 xu.
Chay    : python Chuong3_Bai3.6.py
"""


so_tang = int(input('So tang n: '))
tong = 0
tien_tang = 1                     # tang 1 duoc 1 xu
for tang in range(1, so_tang + 1):
    tong += tien_tang
    tien_tang *= 2                # tang ke tiep gap doi
do_la = tong // 100               # 100 xu = 1 do la, tinh tren so nguyen
xu_le = tong % 100
print(f'{tong:,} xu = {do_la:,}.{xu_le:02d} USD')
