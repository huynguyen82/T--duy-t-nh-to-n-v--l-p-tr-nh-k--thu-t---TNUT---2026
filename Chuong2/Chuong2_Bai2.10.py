"""Bai 2.10 (TH1) - Chuong trinh tinh chi so ky thuat cua dong co dien DC-01.

Dau vao : U (V), I (A), cos(phi), I_dm (A), T (do C) - nhap tu ban phim.
Dau ra  : P (kW), S (kVA), he so tai (%), du tru nhiet toi 95 do C;
          hoac cac dong bao loi du lieu.
Tep kem : Chuong2_Bai2.10_ThiNghiemSaiSo.py, Chuong2_Bai2.10_PhieuThiNghiem.md
Chay    : python Chuong2_Bai2.10.py  (du lieu mau: 380 50 0.85 50 88)
"""


import math

CAN3 = math.sqrt(3)
NGUONG_CANH_BAO_T = 95.0       # do C - nguong gia dinh cua giao trinh

# ---- Nhap: chuyen kieu tuong minh bang float
u = float(input('Dien ap day U (V): '))
i = float(input('Dong dien I (A): '))
cos_phi = float(input('He so cong suat cos(phi): '))
i_dm = float(input('Dong dinh muc I_dm (A): '))
t = float(input('Nhiet do cuon day T (do C): '))

# ---- Kiem tra hop le
hop_le = True
if u <= 0:
    print('Loi: dien ap U phai lon hon 0')
    hop_le = False
if i < 0:
    print('Loi: dong dien I khong duoc am')
    hop_le = False
if cos_phi < 0 or cos_phi > 1:
    print('Loi: he so cong suat phai thuoc doan [0; 1]')
    hop_le = False
if i_dm <= 0:
    print('Loi: dong dinh muc phai lon hon 0')
    hop_le = False
if t < -40 or t > 200:
    print('Loi: nhiet do ngoai pham vi do [-40; 200] do C')
    hop_le = False

# ---- Tinh va in (chi khi du lieu hop le)
if hop_le:
    p = CAN3 * u * i * cos_phi / 1000             # kW
    s = CAN3 * u * i / 1000                       # kVA
    he_so_tai = i / i_dm * 100                    # %
    du_tru_nhiet = NGUONG_CANH_BAO_T - t          # do C
    print(f'Cong suat tac dung P : {p:8.2f} kW')
    print(f'Cong suat bieu kien S: {s:8.2f} kVA')
    print(f'He so tai            : {he_so_tai:8.1f} %')
    print(f'Du tru nhiet toi 95 C: {du_tru_nhiet:8.1f} do C')
