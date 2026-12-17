"""Bai 6.13 - Sua sau loi trong hai doan ma sinh tu dong (chon_tiet_dien,
cong_suat_3pha) va bo kiem thu day du.

Chay    : python Chuong6_Bai6.13.py
"""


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


def kiem_thu_tiet_dien(ham):
    print('chon_tiet_dien:')
    for i_lv, mong_doi in ((10, 1.5), (18, 1.5), (18.1, 2.5), (24, 2.5),
                           (31, 4), (39, 6), (40, 10), (54, 10), (54.1, None)):
        kiem_tra(f'i_lv = {i_lv}', ham(i_lv), mong_doi)
    kiem_tra_gay_loi('i_lv = 0 -> ValueError', ham, ValueError, 0)
    kiem_tra_gay_loi('i_lv = -5 -> ValueError', ham, ValueError, -5)


def kiem_thu_cong_suat(ham):
    print('cong_suat_3pha:')
    kiem_tra('(380, 10, 1) = 6.58 kW', ham(380, 10, 1), 6.58, sai_so=0.005)
    kiem_tra('(380, 10, 0.85) = 5.595 kW', ham(380, 10, 0.85), 5.595, sai_so=0.001)
    kiem_tra('BIEN cos = 0 -> 0 kW', ham(380, 10, 0), 0.0, sai_so=1e-12)
    kiem_tra_gay_loi('BIEN cos = 1.5 -> ValueError', ham, ValueError, 380, 10, 1.5)
    kiem_tra_gay_loi('cos = -0.1 -> ValueError', ham, ValueError, 380, 10, -0.1)
    kiem_tra_gay_loi("u = '380' (chuoi) -> TypeError", ham, TypeError, '380', 10, 1)


def chay(tiet_dien, cong_suat):
    dat_lai()
    kiem_thu_tiet_dien(tiet_dien)
    kiem_thu_cong_suat(cong_suat)
    return tong_ket()


import math

BANG_TIET_DIEN = [(1.5, 18), (2.5, 24), (4, 31), (6, 39), (10, 54)]   # mm2, A


def chon_tiet_dien(i_lv, bang=BANG_TIET_DIEN):
    """Gia thiet: i_lv la so (A).
       Tra ve: tiet dien nho nhat (mm2) co dong cho phep >= i_lv;
               None neu i_lv > dong cho phep lon nhat cua bang.
       Gay ra ValueError neu i_lv <= 0."""
    if i_lv <= 0:
        raise ValueError(f'Dong lam viec phai duong, nhan {i_lv}')
    for tiet_dien, i_cho_phep in sorted(bang):
        if i_cho_phep >= i_lv:
            return tiet_dien
    return None


def cong_suat_3pha(u_day, i_day, cos_phi):
    """Gia thiet: u_day (V), i_day (A), cos_phi la so.
       Tra ve: cong suat tac dung (kW) = sqrt(3) * U * I * cos_phi / 1000.
       Gay ra ValueError neu cos_phi ngoai [0; 1]; TypeError neu tham so
       khong phai so (khong bat - loi lap trinh phai lo ra)."""
    if not 0 <= cos_phi <= 1:
        raise ValueError(f'cos_phi phai trong [0; 1], nhan {cos_phi}')
    return math.sqrt(3) * u_day * i_day * cos_phi / 1000


if __name__ == '__main__':
    chay(chon_tiet_dien, cong_suat_3pha)
