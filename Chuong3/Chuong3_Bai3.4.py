"""Bai 3.4 - Tra tiet dien day dong cho nhieu gia tri I_lv, dung khi nhap 0.

Dau vao : day so thuc, moi so mot dong, ket thuc bang 0.
Dau ra  : moi gia tri -> tiet dien (mm2) hoac thong bao.
Chay    : python Chuong3_Bai3.4.py
"""


# Moi dong: [dong dien cho phep toi da (A), tiet dien (mm2)], sap tang dan
BANG_TRA = [[18, 1.5], [24, 2.5], [31, 4], [39, 6], [54, 10]]

while True:
    i_lv = float(input('I_lv (A), nhap 0 de dung: '))
    if i_lv == 0:
        break                             # gia tri canh: thoat vong lap
    if i_lv < 0:
        print(f'I_lv = {i_lv:g} A -> Bao loi du lieu dau vao')
    else:
        ket_qua = 'Vuot pham vi bang tra'
        for dong in BANG_TRA:
            if i_lv <= dong[0]:
                ket_qua = str(dong[1]) + ' mm2'
                break                     # gap muc dau tien du lon: dung
        print(f'I_lv = {i_lv:g} A -> {ket_qua}')
