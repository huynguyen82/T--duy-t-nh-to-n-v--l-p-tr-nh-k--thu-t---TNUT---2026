"""Bai 4.10 (TH3) - Bo kiem thu rieng cho Chuong4_Bai4.10.py (in DAT/HONG).

Chay    : python Chuong4_Bai4.10_KiemThu.py  (dat cung thu muc voi chuong trinh)
"""


import importlib.util
import os


def nap_module(ten_tep):
    """Nap mot tep .py theo duong dan (cung thu muc voi tep kiem thu)."""
    thu_muc = os.path.dirname(os.path.abspath(__file__)) \
        if '__file__' in globals() else os.getcwd()
    duong = os.path.join(thu_muc, ten_tep)
    spec = importlib.util.spec_from_file_location('chuong_trinh', duong)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ct = nap_module('Chuong4_Bai4.10.py')


_ket_qua = {'dat': 0, 'hong': 0}


def kiem_tra(mo_ta, thuc_te, mong_doi):
    """Hieu ung phu: in DAT/HONG cho mot ca kiem thu va cap nhat bo dem."""
    if thuc_te == mong_doi:
        _ket_qua['dat'] += 1
        print(f'  DAT  | {mo_ta}')
    else:
        _ket_qua['hong'] += 1
        print(f'  HONG | {mo_ta}: nhan {thuc_te!r}, cho doi {mong_doi!r}')


def tong_ket():
    """In tong so ca dat / hong va tra ve so ca hong."""
    print(f"Tong ket: {_ket_qua['dat']} dat, {_ket_qua['hong']} hong.")
    return _ket_qua['hong']


def kiem_thu_kiem_tra_lan_do():
    print('kiem_tra_lan_do:')
    kiem_tra('hop le', ct.kiem_tra_lan_do(80, 50, 3), None)
    kiem_tra('BIEN t = -40 (dung can duoi)', ct.kiem_tra_lan_do(-40, 50, 3), None)
    kiem_tra('BIEN t = 200 (dung can tren)', ct.kiem_tra_lan_do(200, 50, 3), None)
    kiem_tra('BIEN t = 200.1', ct.kiem_tra_lan_do(200.1, 50, 3),
             'nhiet do ngoai pham vi')
    kiem_tra('BIEN i = 0', ct.kiem_tra_lan_do(80, 0, 3), None)
    kiem_tra('i am', ct.kiem_tra_lan_do(80, -0.1, 3), 'dong dien am')
    kiem_tra('v am', ct.kiem_tra_lan_do(80, 50, -1), 'do rung am')


def kiem_thu_phan_loai():
    print('phan_loai:')
    kiem_tra('binh thuong', ct.phan_loai(70, 40, 2), 'BINH THUONG')
    kiem_tra('BIEN t = 80', ct.phan_loai(80, 40, 2), 'BINH THUONG')
    kiem_tra('BIEN t = 80.1', ct.phan_loai(80.1, 40, 2), 'THEO DOI')
    kiem_tra('BIEN t = 95', ct.phan_loai(95, 40, 2), 'THEO DOI')
    kiem_tra('BIEN i = 60 (1.2 Idm)', ct.phan_loai(70, 60, 2), 'BINH THUONG')
    kiem_tra('BIEN i = 75 (1.5 Idm)', ct.phan_loai(70, 75, 2), 'CANH BAO')
    kiem_tra('BIEN v = 7.1', ct.phan_loai(70, 40, 7.1), 'THEO DOI')
    kiem_tra('su co', ct.phan_loai(121, 40, 2), 'SU CO')
    kiem_tra('i_dm khac: i = 70, i_dm = 60', ct.phan_loai(70, 70, 2, 60),
             'BINH THUONG')


def kiem_thu_thong_ke():
    print('thong_ke:')
    kiem_tra('BIEN day rong', ct.thong_ke([]), None)
    kiem_tra('BIEN mot phan tu', ct.thong_ke([85.0]), (85.0, 85.0, 85.0))
    kiem_tra('co so am', ct.thong_ke([-4.0, -9.0, -2.0]), (-9.0, -2.0, -5.0))


def kiem_thu_dem_trang_thai():
    print('dem_trang_thai:')
    kiem_tra('BIEN danh sach rong', ct.dem_trang_thai([]),
             dict.fromkeys(ct.TRANG_THAI, 0))
    kiem_tra('17 lan do mau + 2 lan loi', ct.dem_trang_thai(ct.DU_LIEU_DO),
             {'BINH THUONG': 3, 'THEO DOI': 9, 'CANH BAO': 4, 'SU CO': 1})
    goc = list(ct.DU_LIEU_DO)
    ct.dem_trang_thai(ct.DU_LIEU_DO)
    kiem_tra('khong sua du lieu vao', ct.DU_LIEU_DO, goc)


def kiem_thu_lap_bao_cao():
    print('lap_bao_cao:')
    kiem_tra('BIEN rong: dong cuoi', ct.lap_bao_cao([])[-1],
             'Khong co lan do hop le')
    bc = ct.lap_bao_cao(ct.DU_LIEU_DO)
    kiem_tra('co dong LOAI cho 2 lan do loi',
             sum('LOAI' in d for d in bc), 2)
    kiem_tra('dong thong ke nhiet do', bc[-1],
             'Nhiet do: min 78.2, max 121.5, tb 89.91 do C')


def chay_tat_ca():
    _ket_qua['dat'] = _ket_qua['hong'] = 0
    for ham in (kiem_thu_kiem_tra_lan_do, kiem_thu_phan_loai,
                kiem_thu_thong_ke, kiem_thu_dem_trang_thai,
                kiem_thu_lap_bao_cao):
        ham()
    return tong_ket()


if __name__ == '__main__':
    chay_tat_ca()
