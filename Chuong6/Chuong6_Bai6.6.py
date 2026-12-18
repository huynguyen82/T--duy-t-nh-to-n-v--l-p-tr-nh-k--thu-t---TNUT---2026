"""Bai 6.6 - Khang dinh (assert) kem thong diep cho trung_binh, cuc_tri,
chuan_hoa, chon_tiet_dien; kiem thu bang kiem_tra_gay_loi.

Chay    : python Chuong6_Bai6.6.py
          python -O Chuong6_Bai6.6.py   (assert bi bo qua - so sanh ket qua)
"""


BANG_TIET_DIEN = [[1.5, 18], [2.5, 24], [4, 31], [6, 39], [10, 54]]   # mm2, A


def la_so(x):
    """Tra ve True neu x la so nguyen hoac so thuc (khong tinh True/False)."""
    return type(x) == int or type(x) == float


def trung_binh(ds):
    """Gia thiet: ds la danh sach so khong rong. Tra ve trung binh cong."""
    assert len(ds) > 0, 'trung_binh: ds khong duoc rong'
    for x in ds:
        assert la_so(x), f'trung_binh: moi phan tu cua ds phai la so, gap {x}'
    return sum(ds) / len(ds)


def cuc_tri(ds):
    """Gia thiet: ds la danh sach so khong rong. Tra ve (nho_nhat, lon_nhat)."""
    assert len(ds) > 0, 'cuc_tri: ds khong duoc rong'
    return min(ds), max(ds)


def chuan_hoa(ds):
    """Gia thiet: ds la danh sach so khong rong.
       Tra ve danh sach moi (x - min) / (max - min); neu max == min tra ve
       danh sach toan 0.0."""
    assert len(ds) > 0, 'chuan_hoa: ds khong duoc rong'
    nho, lon = min(ds), max(ds)
    if lon == nho:
        kq = [0.0] * len(ds)
    else:
        kq = [(x - nho) / (lon - nho) for x in ds]
    for y in kq:                                       # hau dieu kien
        assert 0.0 <= y <= 1.0, f'chuan_hoa: ket qua {y} nam ngoai [0; 1]'
    return kq


def chon_tiet_dien(i_lv):
    """Gia thiet: i_lv la so duong (A).
       Tra ve tiet dien nho nhat (mm2) co dong cho phep >= i_lv; None neu
       i_lv > 54 A."""
    assert la_so(i_lv), f'chon_tiet_dien: i_lv phai la so, nhan {type(i_lv)}'
    assert i_lv > 0, f'chon_tiet_dien: i_lv phai duong, nhan {i_lv}'
    for tiet_dien, i_cho_phep in BANG_TIET_DIEN:
        if i_cho_phep >= i_lv:
            return tiet_dien
    return None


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


def chay_kiem_thu():
    dat_lai()
    kiem_tra('trung_binh([70, 80])', trung_binh([70.0, 80.0]), 75.0)
    kiem_tra_gay_loi('trung_binh([]) -> AssertionError', trung_binh, AssertionError, [])
    kiem_tra_gay_loi("trung_binh(['78.2']) -> AssertionError", trung_binh,
                     AssertionError, ['78.2'])
    kiem_tra('cuc_tri([-4, -9])', cuc_tri([-4.0, -9.0]), (-9.0, -4.0))
    kiem_tra_gay_loi('cuc_tri([]) -> AssertionError', cuc_tri, AssertionError, [])
    kiem_tra('chuan_hoa([10, 20, 30])', chuan_hoa([10, 20, 30]), [0.0, 0.5, 1.0])
    kiem_tra('chuan_hoa([5, 5])', chuan_hoa([5, 5]), [0.0, 0.0])
    kiem_tra_gay_loi('chuan_hoa([]) -> AssertionError', chuan_hoa, AssertionError, [])
    kiem_tra('chon_tiet_dien(18)', chon_tiet_dien(18), 1.5)
    kiem_tra('chon_tiet_dien(54.1)', chon_tiet_dien(54.1), None)
    kiem_tra_gay_loi('chon_tiet_dien(0) -> AssertionError', chon_tiet_dien,
                     AssertionError, 0)
    kiem_tra_gay_loi('chon_tiet_dien(-5) -> AssertionError', chon_tiet_dien,
                     AssertionError, -5)
    kiem_tra_gay_loi("chon_tiet_dien('20') -> AssertionError", chon_tiet_dien,
                     AssertionError, '20')
    return tong_ket()


def thu(mo_ta, ham, doi_so):
    """Hieu ung phu: goi ham(doi_so) va in ket qua hoac ngoai le."""
    try:
        print(f'  {mo_ta:<22} -> {ham(doi_so)}')
    except Exception as e:
        print(f'  {mo_ta:<22} -> {type(e).__name__}: {e}')


if __name__ == '__main__':
    chay_kiem_thu()
    print()
    print('Goi truc tiep voi dau vao vi pham gia thiet:')
    thu('trung_binh([])', trung_binh, [])
    thu('chon_tiet_dien(-5)', chon_tiet_dien, -5)
    thu("chon_tiet_dien('20')", chon_tiet_dien, '20')
