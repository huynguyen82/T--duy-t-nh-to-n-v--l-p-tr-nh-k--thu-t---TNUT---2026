"""Bai 5.10 (TL3) - Bo kiem thu cho Chuong5_Bai5.10.py (co kiem tra khong sua
du lieu vao bang copy.deepcopy).

Chay    : python Chuong5_Bai5.10_KiemThu.py
"""


import importlib.util
import os


def nap_module(ten_tep):
    """Nap mot tep .py cung thu muc theo duong dan (ten tep co dau cham)."""
    thu_muc = os.path.dirname(os.path.abspath(__file__)) \
        if '__file__' in globals() else os.getcwd()
    spec = importlib.util.spec_from_file_location(
        'chuong_trinh', os.path.join(thu_muc, ten_tep))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


import copy

ct = nap_module('Chuong5_Bai5.10.py')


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


def chay_tat_ca():
    _ket_qua['dat'] = _ket_qua['hong'] = 0
    print('phan_loai (i_dm theo thiet bi):')
    kiem_tra('DC-01 I = 60 = 1.2*50', ct.phan_loai(70, 60, 2, 50), 'BINH THUONG')
    kiem_tra('DC-02 I = 25 > 1.2*20', ct.phan_loai(70, 25, 2, 20), 'CANH BAO')
    kiem_tra('BIEN DC-02 I = 30 = 1.5*20', ct.phan_loai(70, 30, 2, 20),
             'CANH BAO')
    kiem_tra('nguong thay doi qua tu dien',
             ct.phan_loai(85, 10, 2, 20, {**ct.NGUONG, 't_theo_doi': 90}),
             'BINH THUONG')
    print('thong_ke / gia_tri:')
    kiem_tra('BIEN rong', ct.thong_ke([]), None)
    kiem_tra('gia tri DC-02', ct.gia_tri(ct.DANH_MUC['DC-02']['so_do']['nhiet_do']),
             [70.0, 82.0])
    print('trang_thai_thiet_bi:')
    kiem_tra('DC-01', [tt for _, tt in ct.trang_thai_thiet_bi(ct.DANH_MUC['DC-01'])],
             ['BINH THUONG', 'THEO DOI', 'CANH BAO', 'CANH BAO', 'SU CO'])
    kiem_tra('BIEN thiet bi khong co lan do',
             ct.trang_thai_thiet_bi({'i_dm': 10, 'so_do': {
                 'nhiet_do': [], 'dong_dien': [], 'do_rung': []}}), [])
    print('thong_ke_theo_nhom:')
    truoc = copy.deepcopy(ct.DANH_MUC)
    kq = ct.thong_ke_theo_nhom(ct.DANH_MUC)
    kiem_tra('khong sua danh muc', ct.DANH_MUC == truoc, True)
    kiem_tra('DC-02 dem', kq['DC-02']['dem'],
             {'BINH THUONG': 1, 'THEO DOI': 0, 'CANH BAO': 1, 'SU CO': 0})
    kiem_tra('DC-01 nhiet do max', kq['DC-01']['nhiet_do'][1], 121.5)
    kiem_tra('BIEN danh muc rong', ct.thong_ke_theo_nhom({}), {})
    return tong_ket()


if __name__ == '__main__':
    chay_tat_ca()
