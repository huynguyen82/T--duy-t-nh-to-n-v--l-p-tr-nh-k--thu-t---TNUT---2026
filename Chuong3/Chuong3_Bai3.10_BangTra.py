"""Bai 3.10 (TL2-TH2) - Bang tra tiet dien day dong theo dong dien cho DC-01.

Dau vao : danh sach 17 lan do cua DC-01 (dong dien I, A).
Dau ra  : tiet dien day toi thieu cho tung lan do va cho dong lon nhat.
Chay    : python Chuong3_Bai3.10_BangTra.py
"""


I_DM = 50.0                                       # A

# (thoi diem, T do C, I A, V mm/s) - 17 dong hop le cua tep mau bai 1.10
DU_LIEU_DO = [
    ('08:00', 78.2, 45.0, 2.8), ('08:01', 79.0, 46.2, 3.0),
    ('08:02', 80.0, 47.5, 3.1), ('08:03', 81.5, 48.0, 3.4),
    ('08:05', 83.9, 49.5, 3.9), ('08:07', 86.4, 51.0, 4.4),
    ('08:08', 88.0, 52.6, 4.5), ('08:10', 91.2, 58.3, 4.9),
    ('08:11', 93.5, 60.2, 5.6), ('08:12', 95.0, 61.0, 6.0),
    ('08:13', 96.4, 61.8, 6.5), ('08:14', 97.8, 62.5, 7.2),
    ('08:15', 94.1, 58.0, 6.1), ('08:16', 90.3, 54.2, 5.2),
    ('08:17', 87.6, 50.1, 4.6), ('08:18', 84.0, 47.9, 4.0),
    ('08:19', 121.5, 76.0, 7.4),
]


BANG_TIET_DIEN = [(18, 1.5), (24, 2.5), (31, 4), (39, 6), (54, 10)]


def tra_tiet_dien(i_lv, bang=BANG_TIET_DIEN):
    """Gia thiet: i_lv > 0 (A); bang sap tang theo dong cho phep.
       Tra ve: tiet dien nho nhat (mm2) co dong cho phep >= i_lv,
               hoac None neu vuot pham vi bang.
       Hieu ung phu: khong co."""
    for i_cho_phep, tiet_dien in bang:
        if i_lv <= i_cho_phep:
            return tiet_dien
    return None


if __name__ == '__main__':
    for thoi_diem, t, i, v in DU_LIEU_DO:
        print(thoi_diem, i, 'A ->', tra_tiet_dien(i))
    i_max = max(i for _, _, i, _ in DU_LIEU_DO)
    print('Dong lon nhat:', i_max, 'A ->', tra_tiet_dien(i_max))
