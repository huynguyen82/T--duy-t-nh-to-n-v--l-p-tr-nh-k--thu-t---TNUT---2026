"""Bai 4.10 (TH3) - Bo kiem thu rieng cho cac ham trong giam_sat_dc01.py
(in DAT/HONG).

Chay    : python Chuong4_Bai4.10_KiemThu.py  (cung thu muc voi giam_sat_dc01.py)
"""


from giam_sat_dc01 import (kiem_tra_lan_do, phan_loai, thong_ke,
                           dem_trang_thai, lap_bao_cao, DU_LIEU_DO)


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


def kiem_thu_kiem_tra_lan_do():
    print('kiem_tra_lan_do:')
    kiem_tra('hop le', kiem_tra_lan_do(80, 50, 3), '')
    kiem_tra('BIEN t = -40 (dung can duoi)', kiem_tra_lan_do(-40, 50, 3), '')
    kiem_tra('BIEN t = 200 (dung can tren)', kiem_tra_lan_do(200, 50, 3), '')
    kiem_tra('BIEN t = 200.1', kiem_tra_lan_do(200.1, 50, 3),
             'nhiet do ngoai pham vi')
    kiem_tra('BIEN i = 0', kiem_tra_lan_do(80, 0, 3), '')
    kiem_tra('i am', kiem_tra_lan_do(80, -0.1, 3), 'dong dien am')
    kiem_tra('v am', kiem_tra_lan_do(80, 50, -1), 'do rung am')


def kiem_thu_phan_loai():
    print('phan_loai:')
    kiem_tra('binh thuong', phan_loai(70, 40, 2), 'BINH THUONG')
    kiem_tra('BIEN t = 80', phan_loai(80, 40, 2), 'BINH THUONG')
    kiem_tra('BIEN t = 80.1', phan_loai(80.1, 40, 2), 'THEO DOI')
    kiem_tra('BIEN t = 95', phan_loai(95, 40, 2), 'THEO DOI')
    kiem_tra('BIEN i = 60 (1.2 Idm)', phan_loai(70, 60, 2), 'BINH THUONG')
    kiem_tra('BIEN i = 75 (1.5 Idm)', phan_loai(70, 75, 2), 'CANH BAO')
    kiem_tra('BIEN v = 7.1', phan_loai(70, 40, 7.1), 'THEO DOI')
    kiem_tra('su co', phan_loai(121, 40, 2), 'SU CO')
    kiem_tra('i_dm khac: i = 70, i_dm = 60', phan_loai(70, 70, 2, 60),
             'BINH THUONG')


def kiem_thu_thong_ke():
    print('thong_ke:')
    kiem_tra('BIEN day rong', thong_ke([]), [])
    kiem_tra('BIEN mot phan tu', thong_ke([85.0]), [85.0, 85.0, 85.0])
    kiem_tra('co so am', thong_ke([-4.0, -9.0, -2.0]), [-9.0, -2.0, -5.0])


def kiem_thu_dem_trang_thai():
    print('dem_trang_thai:')
    kiem_tra('BIEN danh sach rong', dem_trang_thai([]), [0, 0, 0, 0])
    kiem_tra('17 lan do mau + 2 lan loi', dem_trang_thai(DU_LIEU_DO),
             [3, 9, 4, 1])
    so_dong_truoc = len(DU_LIEU_DO)
    dem_trang_thai(DU_LIEU_DO)
    kiem_tra('khong sua du lieu vao', len(DU_LIEU_DO), so_dong_truoc)


def kiem_thu_lap_bao_cao():
    print('lap_bao_cao:')
    kiem_tra('BIEN rong: dong cuoi', lap_bao_cao([])[-1],
             'Khong co lan do hop le')
    bao_cao = lap_bao_cao(DU_LIEU_DO)
    so_dong_loai = 0
    for dong in bao_cao:
        if 'LOAI' in dong:
            so_dong_loai += 1
    kiem_tra('co dong LOAI cho 2 lan do loi', so_dong_loai, 2)
    kiem_tra('dong thong ke nhiet do', bao_cao[-1],
             'Nhiet do: min 78.2, max 121.5, tb 89.91 do C')


def chay_tat_ca():
    """Chay ca nam nhom kiem thu; tra ve so ca hong."""
    dem_ca[0] = dem_ca[1] = 0
    kiem_thu_kiem_tra_lan_do()
    kiem_thu_phan_loai()
    kiem_thu_thong_ke()
    kiem_thu_dem_trang_thai()
    kiem_thu_lap_bao_cao()
    return tong_ket()


so_hong = chay_tat_ca()
