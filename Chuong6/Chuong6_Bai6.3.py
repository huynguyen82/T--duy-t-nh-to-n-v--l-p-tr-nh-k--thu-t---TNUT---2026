"""Bai 6.3 - Kiem thu hop den va hop kinh cho la_nguyen_to (muc 6.1.3); sua loi
x <= 2 thanh x < 2.

Chay    : python Chuong6_Bai6.3.py
"""


def la_nguyen_to_goc(x):
    """Gia thiet x la so nguyen khong am.
       Tra ve True neu x la so nguyen to, False neu nguoc lai.
       (Ban goc muc 6.1.3 - CO LOI.)"""
    if x <= 2:
        return False
    for i in range(2, x):
        if x % i == 0:
            return False
    return True


def la_nguyen_to(x):
    """Gia thiet x la so nguyen khong am.
       Tra ve True neu x la so nguyen to, False neu nguoc lai.
       (Ban da sua.)"""
    if x < 2:
        return False
    for i in range(2, x):
        if x % i == 0:
            return False
    return True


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


HOP_DEN = [[0, False], [1, False], [4, False], [100, False], [9, False],
           [25, False], [17, True], [97, True]]
HOP_KINH = [[2, True],     # bien cua dieu kien x <= 2 (nhanh return som)
            [3, True]]     # x nho nhat di vao vong for; vong lap chay 1 lan


def chay_bo(ten_bo, bo, ham):
    dat_lai()
    for x, mong_doi in bo:
        kiem_tra(f'{ten_bo} x = {x}', ham(x), mong_doi)
    return tong_ket()


if __name__ == '__main__':
    print('Ban goc:')
    chay_bo('', sorted(HOP_DEN + HOP_KINH), la_nguyen_to_goc)
    print('Ban da sua:')
    chay_bo('', sorted(HOP_DEN + HOP_KINH), la_nguyen_to)
