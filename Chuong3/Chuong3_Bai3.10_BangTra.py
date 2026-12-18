"""Bai 3.10 (TL2-TH2) - Bang tra tiet dien day dong theo dong dien cho DC-01.

Dau vao : danh sach 17 lan do cua DC-01 (dong dien I, A), cho san.
Dau ra  : tiet dien day toi thieu cho tung lan do va cho dong lon nhat.
Chay    : python Chuong3_Bai3.10_BangTra.py
"""


I_DM = 50.0                                       # A

# Moi phan tu: [thoi diem, T (do C), I (A), V (mm/s)]
# 17 dong hop le cua tep mau bai 1.10
DU_LIEU_DO = [
    ['08:00', 78.2, 45.0, 2.8], ['08:01', 79.0, 46.2, 3.0],
    ['08:02', 80.0, 47.5, 3.1], ['08:03', 81.5, 48.0, 3.4],
    ['08:05', 83.9, 49.5, 3.9], ['08:07', 86.4, 51.0, 4.4],
    ['08:08', 88.0, 52.6, 4.5], ['08:10', 91.2, 58.3, 4.9],
    ['08:11', 93.5, 60.2, 5.6], ['08:12', 95.0, 61.0, 6.0],
    ['08:13', 96.4, 61.8, 6.5], ['08:14', 97.8, 62.5, 7.2],
    ['08:15', 94.1, 58.0, 6.1], ['08:16', 90.3, 54.2, 5.2],
    ['08:17', 87.6, 50.1, 4.6], ['08:18', 84.0, 47.9, 4.0],
    ['08:19', 121.5, 76.0, 7.4],
]

# Moi dong: [dong cho phep toi da (A), tiet dien (mm2)], sap tang dan
BANG_TIET_DIEN = [[18, 1.5], [24, 2.5], [31, 4], [39, 6], [54, 10]]

i_max = DU_LIEU_DO[0][2]               # mau cuc tri: lay gia tri dau tien
for thoi_diem, t, i, v in DU_LIEU_DO:
    i_lv = i
    tiet_dien = 0                         # 0 nghia la: vuot pham vi bang
    for dong in BANG_TIET_DIEN:
        if i_lv <= dong[0]:
            tiet_dien = dong[1]
            break
    if tiet_dien == 0:
        ket_qua = 'VUOT PHAM VI BANG'
    else:
        ket_qua = str(tiet_dien) + ' mm2'
    print(f'{thoi_diem}: I = {i:5.1f} A -> {ket_qua}')
    if i > i_max:
        i_max = i

i_lv = i_max
tiet_dien = 0                         # 0 nghia la: vuot pham vi bang
for dong in BANG_TIET_DIEN:
    if i_lv <= dong[0]:
        tiet_dien = dong[1]
        break
if tiet_dien == 0:
    ket_qua = 'VUOT PHAM VI BANG'
else:
    ket_qua = str(tiet_dien) + ' mm2'
print('Dong lon nhat trong ca:', i_max, 'A ->', ket_qua)
