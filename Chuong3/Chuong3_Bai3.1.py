"""Bai 3.1 - In chuoi gom n ky tu X (hai loi giai: while va for).

Dau vao : so nguyen n - nhap tu ban phim.
Dau ra  : mot dong gom n ky tu X (dong trong neu n <= 0), in theo ca hai cach.
Chay    : python Chuong3_Bai3.1.py
"""


n = int(input('n = '))

# Loi giai 1: while
ket_qua = ''
dem = 0
while dem < n:
    ket_qua += 'X'
    dem += 1
print('while:', ket_qua)

# Loi giai 2: for
ket_qua = ''
for i in range(n):            # range(0) va range(-5) deu rong
    ket_qua += 'X'
print('for  :', ket_qua)
