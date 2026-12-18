"""Module hinh_hoc - dien tich, chu vi hinh tron; the tich hinh cau, hinh tru.

Quy uoc chung: ban kinh va chieu cao la so thuc KHONG AM (cung mot don vi do
dai); ban kinh hoac chieu cao am -> gay ra ValueError.
"""
import math


def _kiem_tra(ten, gia_tri):
    """Gay ra ValueError neu gia_tri < 0."""
    if gia_tri < 0:
        raise ValueError(f'{ten} khong duoc am: {gia_tri}')


def dien_tich_tron(r):
    """Gia thiet: r >= 0. Tra ve pi * r**2. ValueError neu r < 0."""
    _kiem_tra('ban_kinh', r)
    return math.pi * r ** 2


def chu_vi_tron(r):
    """Gia thiet: r >= 0. Tra ve 2 * pi * r. ValueError neu r < 0."""
    _kiem_tra('ban_kinh', r)
    return 2 * math.pi * r


def the_tich_cau(r):
    """Gia thiet: r >= 0. Tra ve 4/3 * pi * r**3. ValueError neu r < 0."""
    _kiem_tra('ban_kinh', r)
    return 4 / 3 * math.pi * r ** 3


def the_tich_tru(r, h):
    """Gia thiet: r >= 0, h >= 0. Tra ve pi * r**2 * h. ValueError neu am."""
    _kiem_tra('ban_kinh', r)
    _kiem_tra('chieu_cao', h)
    return math.pi * r ** 2 * h


if __name__ == '__main__':
    print('Chay thu hinh_hoc (chi in khi chay truc tiep tep nay):')
    print('  dien_tich_tron(1) =', dien_tich_tron(1))
    print('  the_tich_tru(1, 2) =', the_tich_tru(1, 2))
