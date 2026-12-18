"""Bai 3.3 - So le lon nhat trong 10 so nguyen nhap vao.

Dau vao : 10 so nguyen, moi so mot dong.
Dau ra  : so le lon nhat hoac 'Khong co so le'.
Chay    : python Chuong3_Bai3.3.py
"""


co_so_le = False
lon_nhat = 0
for k in range(10):
    x = int(input(f'So thu {k + 1}: '))
    if x % 2 != 0:                        # chi xet so le
        if not co_so_le or x > lon_nhat:
            lon_nhat = x
            co_so_le = True
if co_so_le:
    print('So le lon nhat:', lon_nhat)
else:
    print('Khong co so le')
