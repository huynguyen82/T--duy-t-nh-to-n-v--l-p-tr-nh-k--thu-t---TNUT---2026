"""Bai 6.7 - Bo kiem thu cho san_loi_ban_goc.py va Chuong6_Bai6.7.py.

Chay    : python Chuong6_Bai6.7_KiemThu.py
"""


import importlib.util
import os


def nap_module(ten_tep, ten_module='chuong_trinh'):
    """Nap mot tep .py cung thu muc theo duong dan (ten tep co dau cham)."""
    thu_muc = os.path.dirname(os.path.abspath(__file__)) \
        if '__file__' in globals() else os.getcwd()
    spec = importlib.util.spec_from_file_location(
        ten_module, os.path.join(thu_muc, ten_tep))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


import contextlib
import io

goc = nap_module('san_loi_ban_goc.py', 'ban_goc')
sua = nap_module('Chuong6_Bai6.7.py', 'ban_sua')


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


def goi(ham, *doi_so):
    try:
        return ham(*doi_so)
    except Exception as e:
        return f'LOI: {type(e).__name__}'


def ghi_tep(ten, noi_dung):
    os.makedirs('du_lieu', exist_ok=True)
    duong = os.path.join('du_lieu', ten)
    with open(duong, 'w', encoding='utf-8') as f:
        f.write(noi_dung)
    return duong


def dau_ra_cua_chay(m, duong):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        kq = goi(m.chay, duong)
    if isinstance(kq, str):
        return kq
    return buf.getvalue().strip().splitlines()[-1]


def bo_kiem_thu(m):
    """Chay toan bo ca tren module m; tra ve danh sach mo ta cac ca HONG."""
    dat_lai()
    hong_truoc = []

    def ca(mo_ta, thuc_te, mong_doi):
        truoc = _dem['hong']
        kiem_tra(mo_ta, thuc_te, mong_doi)
        if _dem['hong'] > truoc:
            hong_truoc.append(mo_ta)

    print('doc_du_lieu:')
    ca('tep 3 so', goi(m.doc_du_lieu, ghi_tep('a.txt', '1.0\n2.0\n3.0\n')),
       [1.0, 2.0, 3.0])
    ca('dong trong o cuoi (loi 1)',
       goi(m.doc_du_lieu, ghi_tep('b.txt', '1.0\n2.0\n\n')), [1.0, 2.0])
    ca('dong hong "LOI" bi bo qua (loi 1)',
       goi(m.doc_du_lieu, ghi_tep('c.txt', '1.0\nLOI\n3.0\n')), [1.0, 3.0])
    print('thong_ke:')
    ca('[10, 1, 1] -> (4.0, 10.0) (loi 2)', goi(m.thong_ke, [10.0, 1.0, 1.0]),
       (4.0, 10.0))
    ca('[-4, -9] -> lon nhat -4 (loi 3)', goi(m.thong_ke, [-4.0, -9.0]),
       (-6.5, -4.0))
    ca('[] -> (None, None) (loi 4)', goi(m.thong_ke, []), (None, None))
    ca('BIEN mot phan tu [5]', goi(m.thong_ke, [5.0]), (5.0, 5.0))
    print('phan_loai:')
    ca('85.1 -> VUOT', goi(m.phan_loai, 85.1), 'VUOT')
    ca('BIEN 85 -> DUNG NGUONG', goi(m.phan_loai, 85.0), 'DUNG NGUONG')
    ca('84.9 -> OK', goi(m.phan_loai, 84.9), 'OK')
    print('chay:')
    ca('[90, 91, 80] -> con lai 1 (loi 5)',
       dau_ra_cua_chay(m, ghi_tep('d.txt', '90.0\n91.0\n80.0\n')), 'Con lai: 1')
    ca('[80, 90] -> con lai 1',
       dau_ra_cua_chay(m, ghi_tep('e.txt', '80.0\n90.0\n')), 'Con lai: 1')
    tong_ket()
    return hong_truoc


if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    print('=== Ban goc ===')
    bo_kiem_thu(goc)
    print('=== Ban da sua ===')
    bo_kiem_thu(sua)
