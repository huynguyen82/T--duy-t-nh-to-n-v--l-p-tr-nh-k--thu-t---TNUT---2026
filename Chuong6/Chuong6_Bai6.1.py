"""Bai 6.1 - nam_trong_doan(x, a, b): phan hoach dau vao va bo kiem thu co ca bien.

Chay    : python Chuong6_Bai6.1.py
"""


def nam_trong_doan(x, a, b):
    """Gia thiet: x, a, b la so thuc.
       Tra ve: True neu a <= x <= b, False neu nguoc lai.
               Neu a > b thi doan rong: luon tra ve False.
       Hieu ung phu: khong co."""
    return a <= x <= b


import math

_dem = {'dat': 0, 'hong': 0}
IN_CHI_TIET = True


def dat_lai():
    """Dua bo dem ve 0 truoc mot luot kiem thu moi."""
    _dem['dat'] = _dem['hong'] = 0


def _ghi(dat, thong_bao):
    _dem['dat' if dat else 'hong'] += 1
    if IN_CHI_TIET:
        print(thong_bao)


def kiem_tra(mo_ta, thuc_te, mong_doi, sai_so=None):
    """Hieu ung phu: in ket qua mot ca kiem thu va cap nhat bo dem."""
    if sai_so is None:
        dat = (thuc_te == mong_doi)
    else:
        try:
            dat = math.isclose(thuc_te, mong_doi, abs_tol=sai_so)
        except TypeError:
            dat = False
    _ghi(dat, f'  DAT  | {mo_ta}' if dat else
         f'  HONG | {mo_ta}: nhan {thuc_te!r}, cho doi {mong_doi!r}')


def kiem_tra_gay_loi(mo_ta, ham, loai_loi, *doi_so):
    """Kiem tra rang ham(*doi_so) gay ra dung loai ngoai le loai_loi."""
    try:
        ham(*doi_so)
    except loai_loi:
        _ghi(True, f'  DAT  | {mo_ta}')
        return
    except Exception as e:
        _ghi(False, f'  HONG | {mo_ta}: gay ra {type(e).__name__} thay vi '
                    f'{loai_loi.__name__}')
        return
    _ghi(False, f'  HONG | {mo_ta}: khong gay ra ngoai le nao')


def tong_ket():
    """In tong so ca dat / hong; tra ve so ca hong."""
    print(f"Tong ket: {_dem['dat']} dat, {_dem['hong']} hong.")
    return _dem['hong']


CA_KIEM_THU = [
    # (mo ta, x, a, b, mong doi)
    ('P1 x < a (xa)',            -5,    0, 10, False),
    ('BIEN x ngay duoi a',      -0.001, 0, 10, False),
    ('BIEN x = a',               0,     0, 10, True),
    ('P3 x o giua',              5,     0, 10, True),
    ('BIEN x = b',               10,    0, 10, True),
    ('BIEN x ngay tren b',       10.001, 0, 10, False),
    ('P5 x > b (xa)',            20,    0, 10, False),
    ('BIEN a = b, x = a',        3,     3, 3,  True),
    ('BIEN a = b, x khac a',     3.001, 3, 3,  False),
    ('BIEN a > b, x giua b va a', 5,    10, 0, False),
    ('BIEN a > b, x = a',        10,    10, 0, False),
    ('so nguyen: x = a - 1',     4,     5, 9,  False),
    ('so nguyen: x = b + 1',     10,    5, 9,  False),
    ('doan am: x = -2 trong [-3, -1]', -2, -3, -1, True),
]


def chay_kiem_thu(ham=nam_trong_doan):
    dat_lai()
    for mo_ta, x, a, b, mong_doi in CA_KIEM_THU:
        kiem_tra(f'{mo_ta}: ({x}, {a}, {b})', ham(x, a, b), mong_doi)
    return tong_ket()


if __name__ == '__main__':
    chay_kiem_thu()
