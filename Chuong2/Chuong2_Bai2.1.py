"""Bai 2.1 - Khoi luong thanh thep tron m = rho*pi*d^2*L/4, rho = 7850 kg/m3.

Dau vao : d (mm, > 0), L (m, > 0).
Dau ra  : khoi luong (kg, 2 chu so thap phan).
Chay    : python Chuong2_Bai2.1.py
"""


import math

KHOI_LUONG_RIENG_THEP = 7850          # kg/m3 (hang so, viet hoa)


def khoi_luong_thanh_thep(d_mm, l_m):
    """Gia thiet: d_mm >= 0 (duong kinh, mm); l_m >= 0 (chieu dai, m).
       Tra ve: khoi luong thanh thep tron (kg).
       Hieu ung phu: khong co."""
    d_m = d_mm / 1000                 # DOI DON VI: mm -> m, dung phep chia /
    return KHOI_LUONG_RIENG_THEP * math.pi * d_m ** 2 * l_m / 4


def hoi(loi_nhac):
    """Doc mot dong tu ban phim; tra ve '' neu khong con du lieu vao."""
    try:
        return input(loi_nhac).strip()
    except EOFError:
        return ''


if __name__ == '__main__':
    for d, l in [(10, 1.0), (20, 6.0), (0, 5.0)]:
        print(f'd = {d} mm, L = {l} m -> {khoi_luong_thanh_thep(d, l):.2f} kg')
    while True:
        s = hoi('\nDuong kinh d (mm) (Enter de thoat): ')
        if s == '':
            break
        l = float(hoi('Chieu dai L (m): '))
        print(f'Khoi luong: {khoi_luong_thanh_thep(float(s), l):.2f} kg')
