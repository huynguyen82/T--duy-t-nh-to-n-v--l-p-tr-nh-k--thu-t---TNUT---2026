"""Bai 2.10 (TH1) - Nam thi nghiem sai so tren du lieu dong co DC-01.

Chay    : python Chuong2_Bai2.10_ThiNghiemSaiSo.py
Ket qua va giai thich: Chuong2_Bai2.10_PhieuThiNghiem.md
"""


import math

U, I_DM, COS_PHI = 380.0, 50.0, 0.85
P_KW = math.sqrt(3) * U * I_DM * COS_PHI / 1000


def thi_nghiem_1():
    nguong = 1.1 * I_DM
    return nguong, 55.0 >= nguong


def thi_nghiem_2():
    a = 0.0
    for _ in range(240):
        a += P_KW * 0.1
    return a, P_KW * 24, a == P_KW * 24, abs(a - P_KW * 24)


def thi_nghiem_3():
    p_w, gio = 1870, 7
    return p_w * gio // 1000, p_w * gio / 1000


def thi_nghiem_4():
    tong = 1e16                       # Wh, bo dem tich luy rat lon
    for _ in range(1000):
        tong += 1.0                   # moi lan cong 1 Wh
    return tong - 1e16, (1e16 + 1.0) + 1.0 - 1e16, 1e16 + (1.0 + 1.0) - 1e16


def thi_nghiem_5():
    t_sau, t_truoc = 95.0000001, 95.0
    d = t_sau - t_truoc
    return d, abs(d - 1e-7) / 1e-7


if __name__ == '__main__':
    for so, tn in enumerate((thi_nghiem_1, thi_nghiem_2, thi_nghiem_3,
                             thi_nghiem_4, thi_nghiem_5), start=1):
        print(f'Thi nghiem {so}:', tn())
