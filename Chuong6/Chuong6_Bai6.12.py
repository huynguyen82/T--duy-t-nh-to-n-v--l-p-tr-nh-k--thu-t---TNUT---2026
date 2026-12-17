"""Bai 6.12 - Kiem chung ham dem_vuot_nguong do AI sinh (vi du muc 6.7.3):
6 ca kiem thu viet truoc, bang ket qua, ban da sua.

Chay    : python Chuong6_Bai6.12.py
"""


SAU_CA = [
    # (ca, so_lieu, nguong, mong_doi, loai ca)
    (1, [90.0, 80.0, 95.0], 85.0, 2, 'Thong thuong'),
    (2, [], 85.0, 0, 'Bien: danh sach rong'),
    (3, [85.0], 85.0, 0, 'Bien: dung bang nguong'),
    (4, [85.1], 85.0, 1, 'Bien: ngay tren nguong'),
    (5, [84.9], 85.0, 0, 'Bien: ngay duoi nguong'),
    (6, [-4.0, -9.0], -5.0, 1, 'Bien: gia tri am'),
]


def nap_ham(ma_nguon, ten='dem_vuot_nguong'):
    """Nap ham ten tu chuoi ma_nguon (ma dan nguyen van)."""
    khong_gian = {}
    exec(ma_nguon, khong_gian)
    return khong_gian[ten]


def bang_ket_qua(ham):
    """In bang Ca | Mong doi | Thuc te | Ket luan; tra ve so ca HONG."""
    hong = 0
    print(f"{'Ca':<4}{'Mong doi':>9}{'Thuc te':>9}  Ket luan  ({'loai ca'})")
    for ca, so_lieu, nguong, mong_doi, loai in SAU_CA:
        try:
            thuc_te = ham(list(so_lieu), nguong)
        except Exception as e:
            thuc_te = type(e).__name__
        ok = thuc_te == mong_doi
        hong += not ok
        print(f"{ca:<4}{mong_doi:>9}{thuc_te!s:>9}  {'DAT ' if ok else 'HONG'}      ({loai})")
    print(f'=> {hong} ca hong / {len(SAU_CA)}')
    return hong


def dem_vuot_nguong(so_lieu, nguong):
    """Gia thiet: so_lieu la danh sach so; nguong la so.
       Tra ve: so phan tu lon hon nguong; gia tri dung bang nguong
               khong tinh la vuot. Danh sach rong tra ve 0.
       Hieu ung phu: khong co."""
    dem = 0
    for v in so_lieu:
        if v > nguong:
            dem += 1
    return dem


MA_NHAN_DUOC = r'''
def dem_vuot_nguong(so_lieu, nguong):
    dem = 0
    for i in range(1, len(so_lieu)):
        if so_lieu[i] >= nguong:
            dem += 1
    return dem
'''


if __name__ == '__main__':
    print('Ma nhan duoc:')
    bang_ket_qua(nap_ham(MA_NHAN_DUOC))
    print('Ma da sua:')
    bang_ket_qua(dem_vuot_nguong)
