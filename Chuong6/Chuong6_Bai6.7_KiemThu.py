"""Bai 6.7 - Bo kiem thu cho san_loi_ban_goc.py va Chuong6_Bai6.7.py.

Chay    : python Chuong6_Bai6.7_KiemThu.py
"""


import contextlib
import io
import os

import san_loi_ban_goc as goc
import san_loi_da_sua as sua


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


def goi(ham, doi_so):
    try:
        return ham(doi_so)
    except Exception as e:
        return f'LOI: {type(e).__name__}'


def ghi_tep(ten, noi_dung):
    duong = os.path.join('du_lieu', ten)
    with open(duong, 'w', encoding='utf-8') as f:
        f.write(noi_dung)
    return duong


def dong_cuoi_in_ra(m, duong):
    """Goi m.chay(duong); tra ve dong cuoi cung ma ham in ra man hinh."""
    bo_dem = io.StringIO()
    with contextlib.redirect_stdout(bo_dem):
        kq = goi(m.chay, duong)
    if type(kq) == str:                   # chay gay ngoai le
        return kq
    return bo_dem.getvalue().strip().split('\n')[-1]


def bo_kiem_thu(m):
    """Chay toan bo ca tren module m; tra ve so ca HONG."""
    dat_lai()
    print('doc_du_lieu:')
    kiem_tra('tep 3 so', goi(m.doc_du_lieu, ghi_tep('a.txt', '1.0\n2.0\n3.0\n')),
             [1.0, 2.0, 3.0])
    kiem_tra('dong trong o cuoi (loi 1)',
             goi(m.doc_du_lieu, ghi_tep('b.txt', '1.0\n2.0\n\n')), [1.0, 2.0])
    kiem_tra('dong hong "LOI" bi bo qua (loi 1)',
             goi(m.doc_du_lieu, ghi_tep('c.txt', '1.0\nLOI\n3.0\n')), [1.0, 3.0])
    print('thong_ke:')
    kiem_tra('[10, 1, 1] -> (4.0, 10.0) (loi 2)', goi(m.thong_ke, [10.0, 1.0, 1.0]),
             (4.0, 10.0))
    kiem_tra('[-4, -9] -> lon nhat -4 (loi 3)', goi(m.thong_ke, [-4.0, -9.0]),
             (-6.5, -4.0))
    kiem_tra('[] -> (None, None) (loi 4)', goi(m.thong_ke, []), (None, None))
    kiem_tra('BIEN mot phan tu [5]', goi(m.thong_ke, [5.0]), (5.0, 5.0))
    print('phan_loai:')
    kiem_tra('85.1 -> VUOT', goi(m.phan_loai, 85.1), 'VUOT')
    kiem_tra('BIEN 85 -> DUNG NGUONG', goi(m.phan_loai, 85.0), 'DUNG NGUONG')
    kiem_tra('84.9 -> OK', goi(m.phan_loai, 84.9), 'OK')
    print('chay:')
    kiem_tra('[90, 91, 80] -> con lai 1 (loi 5)',
             dong_cuoi_in_ra(m, ghi_tep('d.txt', '90.0\n91.0\n80.0\n')), 'Con lai: 1')
    kiem_tra('[80, 90] -> con lai 1',
             dong_cuoi_in_ra(m, ghi_tep('e.txt', '80.0\n90.0\n')), 'Con lai: 1')
    return tong_ket()


if __name__ == '__main__':
    print('=== Ban goc ===')
    bo_kiem_thu(goc)
    print('=== Ban da sua ===')
    bo_kiem_thu(sua)
