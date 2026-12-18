"""Bai 5.10 (TL3) - Bo kiem thu cho module cau_truc_dc01.py (co kiem tra khong
sua du lieu vao bang copy.deepcopy).

Chay    : python Chuong5_Bai5.10_KiemThu.py  (cung thu muc voi cau_truc_dc01.py)
"""


import copy

import cau_truc_dc01 as ct


dem_ca = [0, 0]                 # [so ca DAT, so ca HONG]


def kiem_tra(mo_ta, thuc_te, mong_doi):
    """In DAT/HONG cho mot ca kiem thu (khuon mau muc 4.6.3)."""
    if thuc_te == mong_doi:
        dem_ca[0] = dem_ca[0] + 1
        print(f'DAT  : {mo_ta}')
    else:
        dem_ca[1] = dem_ca[1] + 1
        print(f'HONG : {mo_ta} -> nhan {thuc_te}, cho doi {mong_doi}')


def tong_ket():
    """In tong so ca dat / hong; tra ve so ca hong."""
    print(f'Tong ket: {dem_ca[0]} dat, {dem_ca[1]} hong.')
    return dem_ca[1]


def chay_tat_ca():
    dem_ca[0] = dem_ca[1] = 0
    print('phan_loai (i_dm theo thiet bi):')
    kiem_tra('DC-01 I = 60 = 1.2*50', ct.phan_loai(70, 60, 2, 50), 'BINH THUONG')
    kiem_tra('DC-02 I = 25 > 1.2*20', ct.phan_loai(70, 25, 2, 20), 'CANH BAO')
    kiem_tra('BIEN DC-02 I = 30 = 1.5*20', ct.phan_loai(70, 30, 2, 20),
             'CANH BAO')
    nguong_moi = copy.deepcopy(ct.NGUONG)
    nguong_moi['t_theo_doi'] = 90
    kiem_tra('nguong thay doi qua tu dien',
             ct.phan_loai(85, 10, 2, 20, nguong_moi), 'BINH THUONG')
    print('thong_ke / gia_tri:')
    kiem_tra('BIEN rong', ct.thong_ke([]), None)
    kiem_tra('gia tri DC-02', ct.gia_tri(ct.DANH_MUC['DC-02']['so_do']['nhiet_do']),
             [70.0, 82.0])
    print('trang_thai_thiet_bi:')
    kiem_tra('DC-01', [tt for td, tt in ct.trang_thai_thiet_bi(ct.DANH_MUC['DC-01'])],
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
