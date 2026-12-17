"""Bai 6.10 (TL4) - Bo kiem thu 31 ca (14 ca bien) cho Chuong6_Bai6.10.py;
in tong ket so ca dat / hong.

Chay    : python Chuong6_Bai6.10_KiemThu.py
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


ct = nap_module('Chuong6_Bai6.10.py')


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


def ghi(ten, noi_dung, che_do='w'):
    os.makedirs('du_lieu', exist_ok=True)
    duong = os.path.join('du_lieu', ten)
    if che_do == 'wb':
        with open(duong, 'wb') as f:
            f.write(noi_dung)
    else:
        with open(duong, 'w', encoding='utf-8') as f:
            f.write(noi_dung)
    return duong


def chay_tat_ca():
    dat_lai()
    print('chuyen_so:')
    kiem_tra('"78.2"', ct.chuyen_so('78.2'), 78.2)
    kiem_tra('"97,8" dau phay', ct.chuyen_so('97,8'), 97.8)
    kiem_tra('"" -> None', ct.chuyen_so(''), None)
    kiem_tra('"LOI_CAM_BIEN" -> None', ct.chuyen_so('LOI_CAM_BIEN'), None)
    print('phan_tich_dong:')
    kiem_tra('dong hop le', ct.phan_tich_dong('t;78.2;45;2.8')[0]['dong_dien'], 45.0)
    kiem_tra('thieu truong', ct.phan_tich_dong('t;78.2;45'), (None, 'thieu truong'))
    kiem_tra('o trong', ct.phan_tich_dong('t;;45;2.8')[1], 'o trong: nhiet_do')
    kiem_tra('khong phai so o cot 3', ct.phan_tich_dong('t;78;x;2.8')[1],
             'khong phai so: dong_dien')
    kiem_tra('BIEN B6 T = -40 hop le', ct.phan_tich_dong('t;-40;45;2')[1], None)
    kiem_tra('BIEN B6 T = 200 hop le', ct.phan_tich_dong('t;200;45;2')[1], None)
    kiem_tra('BIEN B7 T = 200.1 bi loai', ct.phan_tich_dong('t;200.1;45;2')[1],
             'ngoai pham vi: nhiet_do')
    print('phan_loai:')
    kiem_tra('BIEN B1 T = 80', ct.phan_loai(80, 40, 2), 'BINH THUONG')
    kiem_tra('BIEN B2 T = 95', ct.phan_loai(95, 40, 2), 'THEO DOI')
    kiem_tra('BIEN B3 T = 120', ct.phan_loai(120, 40, 2), 'CANH BAO')
    kiem_tra('BIEN B3 T = 120.1', ct.phan_loai(120.1, 40, 2), 'SU CO')
    kiem_tra('BIEN B4 I = 60', ct.phan_loai(70, 60, 2), 'BINH THUONG')
    kiem_tra('BIEN B5 V = 7.1', ct.phan_loai(70, 40, 7.1), 'THEO DOI')
    kiem_tra_gay_loi('i_dm = 0 -> AssertionError', ct.phan_loai, AssertionError,
                     70, 40, 2, 0)
    print('thong_ke / dem / ti le:')
    kiem_tra('BIEN B8 mot phan tu', ct.thong_ke([5.0]),
             {'nho_nhat': 5.0, 'lon_nhat': 5.0, 'trung_binh': 5.0})
    kiem_tra_gay_loi('BIEN B12 thong_ke([]) -> AssertionError', ct.thong_ke,
                     AssertionError, [])
    kiem_tra('BIEN B9 dem rong', ct.dem_trang_thai([]),
             dict.fromkeys(ct.TRANG_THAI, 0))
    kiem_tra('BIEN B10 ti le 0/0', ct.ti_le_loai(0, 0), 0.0)
    kiem_tra('ti le 17/3 = 15 %', ct.ti_le_loai(17, 3), 15.0)
    print('doc_so_lieu / main:')
    du_lieu, nhat_ky = ct.doc_so_lieu(os.path.join('du_lieu', 'dong_co_DC01.csv'))
    kiem_tra('DC-01: 17 hop le, 3 loai', (len(du_lieu), len(nhat_ky)), (17, 3))
    kiem_tra('DC-01: dem trang thai', ct.dem_trang_thai(du_lieu),
             {'BINH THUONG': 3, 'THEO DOI': 9, 'CANH BAO': 4, 'SU CO': 1})
    kiem_tra('BIEN B11 tep chi co tieu de',
             ct.doc_so_lieu(ghi('chi_tieu_de.csv', 'thoi_diem;nhiet_do;dong_dien;do_rung\n')),
             ([], []))
    kiem_tra('trung thoi diem bi loai',
             ct.doc_so_lieu(ghi('trung.csv', 'td\nt1;80;40;2\nt1;81;40;2\n'))[1][0][2],
             'trung thoi diem')
    kiem_tra_gay_loi('tep khong ton tai -> LoiDuLieu', ct.doc_so_lieu,
                     ct.LoiDuLieu, 'du_lieu/khong_co.csv')
    kiem_tra_gay_loi('tep khong phai UTF-8 -> LoiDuLieu', ct.doc_so_lieu,
                     ct.LoiDuLieu, ghi('nhi_phan.csv', b'\xff\xfe\x00\x81', 'wb'))
    kiem_tra_gay_loi('ghi vao thu muc khong ton tai -> LoiDuLieu', ct.ghi_csv,
                     ct.LoiDuLieu, 'khong_co_thu_muc/ra.csv', [])
    loi = io.StringIO()
    with contextlib.redirect_stderr(loi), contextlib.redirect_stdout(io.StringIO()):
        ma = ct.main('du_lieu/khong_co.csv')
    kiem_tra('main: tep khong ton tai -> ma thoat 1 + thong bao',
             (ma, 'Khong tim thay' in loi.getvalue()), (1, True))
    return tong_ket()


import contextlib
import io


if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    chay_tat_ca()
