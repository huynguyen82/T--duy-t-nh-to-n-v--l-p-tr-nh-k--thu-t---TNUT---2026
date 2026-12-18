"""Bai 3.7 - Thong ke so lieu do nhap tu ban phim (ket thuc bang dong trong).

Dau vao : nguong, sau do day so thuc (moi so mot dong, dong trong de dung).
Dau ra  : so mau, min, max, trung binh, so lan vuot nguong (> nguong).
Chay    : python Chuong3_Bai3.7.py
"""


nguong = float(input('Nguong: '))
so_mau = 0
tong = 0.0
vuot = 0
nho_nhat = 0.0
lon_nhat = 0.0
while True:
    dong = input('Gia tri (dong trong de ket thuc): ')
    if dong.strip() == '':
        break
    v = float(dong)
    so_mau += 1                           # mau dem
    tong += v                             # mau tich luy
    if so_mau == 1 or v < nho_nhat:       # mau cuc tri: gia tri dau tien
        nho_nhat = v                      # luon thanh min/max ban dau
    if so_mau == 1 or v > lon_nhat:
        lon_nhat = v
    if v > nguong:                        # dem co dieu kien (bang nguong khong tinh)
        vuot += 1
if so_mau == 0:
    ket_qua = 'Khong co du lieu'
else:
    ket_qua = (f'{so_mau} mau; min {nho_nhat:.2f}; max {lon_nhat:.2f};'
               f' tb {tong / so_mau:.2f}; vuot {vuot} lan')
print(ket_qua)
