"""Bai 3.4 - Tra tiet dien day dong cho nhieu gia tri I_lv, dung khi nhap 0.

Dau vao : day so thuc, ket thuc bang 0.
Dau ra  : moi gia tri -> tiet dien (mm2) hoac thong bao.
Chay    : python Chuong3_Bai3.4.py
"""


BANG_TRA = [(18, 1.5), (24, 2.5), (31, 4), (39, 6), (54, 10)]   # (I max, mm2)


def chon_tiet_dien(i_lv):
    """Gia thiet: i_lv la so thuc (A).
       Tra ve: tiet dien (mm2); 'Vuot pham vi bang tra' neu i_lv > 54;
               'Bao loi du lieu dau vao' neu i_lv <= 0."""
    if i_lv <= 0:
        return 'Bao loi du lieu dau vao'
    for i_max, tiet_dien in BANG_TRA:
        if i_lv <= i_max:
            return tiet_dien
    return 'Vuot pham vi bang tra'


def xu_ly_day(cac_dong_nhap):
    """Gia thiet: cac_dong_nhap la danh sach chuoi so (mo phong ban phim).
       Tra ve: danh sach dong ket qua; dung ngay khi gap gia tri 0
               (gia tri 0 va cac dong sau no khong duoc xu ly).
       Hieu ung phu: khong co."""
    ket_qua = []
    for dong in cac_dong_nhap:
        i_lv = float(dong)
        if i_lv == 0:
            break
        ket_qua.append(f'I_lv = {i_lv:g} A -> {chon_tiet_dien(i_lv)}')
    return ket_qua


def hoi(loi_nhac):
    """Doc mot dong tu ban phim; tra ve '' neu khong con du lieu vao."""
    try:
        return input(loi_nhac).strip()
    except EOFError:
        return ''


if __name__ == '__main__':
    while True:
        s = hoi('I_lv (A), nhap 0 de dung: ')
        if s == '' or float(s) == 0:
            break
        i_lv = float(s)
        print(f'  -> {chon_tiet_dien(i_lv)}')
