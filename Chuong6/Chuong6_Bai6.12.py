"""Bai 6.12 - Kiem chung ham dem_vuot_nguong do AI sinh (vi du muc 6.7.3):
6 ca kiem thu viet truoc, bang ket qua, ban da sua.

Chay    : python Chuong6_Bai6.12.py
"""


SAU_CA = [
    # [ca, so_lieu, nguong, mong_doi, loai ca]
    [1, [90.0, 80.0, 95.0], 85.0, 2, 'Thong thuong'],
    [2, [], 85.0, 0, 'Bien: danh sach rong'],
    [3, [85.0], 85.0, 0, 'Bien: dung bang nguong'],
    [4, [85.1], 85.0, 1, 'Bien: ngay tren nguong'],
    [5, [84.9], 85.0, 0, 'Bien: ngay duoi nguong'],
    [6, [-4.0, -9.0], -5.0, 1, 'Bien: gia tri am'],
]


def bang_ket_qua(ham):
    """In bang Ca | Mong doi | Thuc te | Ket luan; tra ve so ca HONG."""
    hong = 0
    print(f"{'Ca':<4}{'Mong doi':>9}{'Thuc te':>9}  Ket luan  (loai ca)")
    for ca, so_lieu, nguong, mong_doi, loai in SAU_CA:
        try:
            thuc_te = ham(so_lieu.copy(), nguong)
        except Exception as e:
            thuc_te = type(e).__name__
        if thuc_te == mong_doi:
            ket_luan = 'DAT '
        else:
            ket_luan = 'HONG'
            hong += 1
        print(f"{ca:<4}{mong_doi:>9}{str(thuc_te):>9}  {ket_luan}      ({loai})")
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


# ----- Ma nhan duoc (nguyen van)
def dem_vuot_nguong(so_lieu, nguong):
    dem = 0
    for i in range(1, len(so_lieu)):
        if so_lieu[i] >= nguong:
            dem += 1
    return dem


ham_ai = dem_vuot_nguong   # giu lai truoc khi dinh nghia ban da sua


if __name__ == '__main__':
    print('Ma nhan duoc:')
    bang_ket_qua(ham_ai)
    print('Ma da sua:')
    bang_ket_qua(dem_vuot_nguong)
