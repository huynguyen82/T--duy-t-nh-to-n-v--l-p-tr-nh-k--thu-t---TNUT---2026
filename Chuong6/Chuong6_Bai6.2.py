"""Bai 6.2 - tong_chu_so(s): ban try/except va ban kiem tra '0' <= ch <= '9'.

Chay    : python Chuong6_Bai6.2.py
"""


def tong_chu_so(s):
    """Gia thiet: s la chuoi.
       Tra ve: tong cac chu so thap phan 0-9 xuat hien trong s ('' -> 0).
       Hieu ung phu: khong co."""
    tong = 0
    for ch in s:
        try:
            tong += int(ch)
        except ValueError:
            pass                    # ky tu khong phai chu so: bo qua
    return tong


def tong_chu_so_isdigit(s):
    """Nhu tong_chu_so, khong dung try/except.
       Chi nhan '0'..'9' (khong dung isdigit tran - xem giai thich)."""
    tong = 0
    for ch in s:
        if '0' <= ch <= '9':
            tong += int(ch)
    return tong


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


CA = [['a2b3c', 5], ['', 0], ['abc', 0], ['123', 6], ['-12', 3],
      ['7', 7], ['1 0 9', 10]]


def chay_kiem_thu():
    dat_lai()
    for s, mong_doi in CA:
        kiem_tra(f"tong_chu_so('{s}')", tong_chu_so(s), mong_doi)
    kiem_tra_gay_loi('tong_chu_so(123) gay TypeError', tong_chu_so, TypeError, 123)
    for s, mong_doi in CA:
        kiem_tra(f"tong_chu_so_isdigit('{s}')", tong_chu_so_isdigit(s), mong_doi)
    kiem_tra_gay_loi('tong_chu_so_isdigit(123) gay TypeError',
                     tong_chu_so_isdigit, TypeError, 123)
    return tong_ket()


if __name__ == '__main__':
    chay_kiem_thu()
