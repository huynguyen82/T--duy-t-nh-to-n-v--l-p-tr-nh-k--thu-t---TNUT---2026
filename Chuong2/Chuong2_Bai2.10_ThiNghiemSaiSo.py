"""Bai 2.10 (TH1) - Nam thi nghiem sai so tren du lieu dong co DC-01.

Chay    : python Chuong2_Bai2.10_ThiNghiemSaiSo.py
Ket qua va giai thich: Chuong2_Bai2.10_PhieuThiNghiem.md
"""


import math

U = 380.0                             # V
I_DM = 50.0                           # A
COS_PHI = 0.85
P_KW = math.sqrt(3) * U * I_DM * COS_PHI / 1000
print('Dong co DC-01: P =', P_KW, 'kW')

# Thi nghiem 1 - so sanh voi nguong tinh bang phep nhan
nguong = 1.1 * I_DM                   # qua tai nhe khi I >= 1.1 * I_dm
print('TN1: nguong =', nguong, '| 55.0 >= nguong ?', 55.0 >= nguong)

# Thi nghiem 2 - tich luy dien nang theo buoc 0.1 h trong 24 h
a = 0.0
for k in range(240):
    a = a + P_KW * 0.1
b = P_KW * 24
print('TN2: cong 240 lan =', a, '| nhan 1 lan =', b, '| bang nhau ?', a == b,
      '| chenh lech =', abs(a - b))

# Thi nghiem 3 - dung nham // khi doi don vi
p_w = 1870                            # W
gio = 7                               # h
print('TN3: dung // ->', p_w * gio // 1000, 'kWh | dung / ->', p_w * gio / 1000, 'kWh')

# Thi nghiem 4 - cong gia tri nho vao bo dem nang luong rat lon
tong = 1e16                           # Wh, bo dem tich luy rat lon
for k in range(1000):
    tong = tong + 1.0                 # moi lan cong 1 Wh
print('TN4: tang them =', tong - 1e16, 'Wh |',
      '(1e16 + 1) + 1 - 1e16 =', (1e16 + 1.0) + 1.0 - 1e16, '|',
      '1e16 + (1 + 1) - 1e16 =', 1e16 + (1.0 + 1.0) - 1e16)

# Thi nghiem 5 - do tang nhiet giua hai lan do rat gan nhau
t_sau = 95.0000001
t_truoc = 95.0
d = t_sau - t_truoc
print('TN5: hieu =', d, '| sai so tuong doi so voi 1e-7 =', abs(d - 1e-7) / 1e-7)
