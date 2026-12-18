"""Bai 2.4 - So le lon nhat trong ba so nguyen (neu khong co: so nho nhat).

Dau vao : ba so nguyen x y z tren mot dong.
Dau ra  : ket qua cua hai loi giai (liet ke 8 truong hop / <= 6 dong).
Chay    : python Chuong2_Bai2.4.py
"""


x, y, z = input('Nhap ba so nguyen x y z: ').split()
x, y, z = int(x), int(y), int(z)

# Loi giai 1: liet ke 8 to hop chan/le
x_le = x % 2 != 0                 # True neu x le
y_le = y % 2 != 0
z_le = z % 2 != 0
if x_le and y_le and z_le:
    ket_qua = max(x, y, z)
elif x_le and y_le and not z_le:
    ket_qua = max(x, y)
elif x_le and not y_le and z_le:
    ket_qua = max(x, z)
elif not x_le and y_le and z_le:
    ket_qua = max(y, z)
elif x_le and not y_le and not z_le:
    ket_qua = x
elif not x_le and y_le and not z_le:
    ket_qua = y
elif not x_le and not y_le and z_le:
    ket_qua = z
else:                             # ca ba deu chan
    ket_qua = min(x, y, z)
print('Loi giai 1:', ket_qua)

# Loi giai 2: khong qua 6 dong
ket_qua = min(x, y, z) - 1        # gia tri "chua tim thay so le"
if x % 2 != 0 and x > ket_qua: ket_qua = x
if y % 2 != 0 and y > ket_qua: ket_qua = y
if z % 2 != 0 and z > ket_qua: ket_qua = z
if ket_qua == min(x, y, z) - 1: ket_qua = min(x, y, z)
print('Loi giai 2:', ket_qua)
