"""Bai 4.6 - Ham xu ly so lieu do: loc_hop_le, trung_binh, do_lech_chuan,
dem_vuot_nguong, chuan_hoa + kich ban kiem thu (rong, 1 phan tu, bang nhau,
co so am).

Chay    : python Chuong4_Bai4.6.py
"""


import math


def loc_hop_le(so_lieu, can_duoi, can_tren):
    """Gia thiet: so_lieu la danh sach so; can_duoi <= can_tren.
       Tra ve: danh sach MOI gom cac v voi can_duoi <= v <= can_tren,
               giu nguyen thu tu. Hieu ung phu: khong co."""
    ket_qua = []
    for v in so_lieu:
        if can_duoi <= v <= can_tren:
            ket_qua.append(v)
    return ket_qua


def trung_binh(so_lieu):
    """Gia thiet: so_lieu la danh sach so.
       Tra ve: trung binh cong; None neu danh sach rong."""
    if len(so_lieu) == 0:
        return None
    return sum(so_lieu) / len(so_lieu)


def do_lech_chuan(so_lieu):
    """Gia thiet: so_lieu la danh sach so.
       Tra ve: do lech chuan TONG THE sqrt(sum((v - tb)**2) / n);
               None neu danh sach rong; 0.0 neu mot phan tu."""
    tb = trung_binh(so_lieu)
    if tb is None:
        return None
    tong_binh_phuong = 0.0
    for v in so_lieu:
        tong_binh_phuong += (v - tb) ** 2
    return math.sqrt(tong_binh_phuong / len(so_lieu))


def dem_vuot_nguong(so_lieu, nguong):
    """Tra ve: so phan tu > nguong (bang nguong khong tinh); rong -> 0."""
    dem = 0
    for v in so_lieu:
        if v > nguong:
            dem += 1
    return dem


def chuan_hoa(so_lieu):
    """Gia thiet: so_lieu la danh sach so.
       Tra ve: danh sach MOI, phan tu (v - min) / (max - min);
               rong -> []; neu max == min (mau so 0) -> moi phan tu 0.0.
       Hieu ung phu: khong co."""
    ket_qua = []
    if len(so_lieu) == 0:
        return ket_qua
    nho = min(so_lieu)
    lon = max(so_lieu)
    for v in so_lieu:
        if lon == nho:
            ket_qua.append(0.0)           # mau so bang 0: quy uoc 0.0
        else:
            ket_qua.append((v - nho) / (lon - nho))
    return ket_qua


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


def gan(a, b, tol=1e-9):
    """Tra ve True neu hai so gan bang nhau (dung sai tol)."""
    return math.isclose(a, b, abs_tol=tol)


def chay_kiem_thu():
    """Chay kich ban; tra ve so ca hong."""
    dem_ca[0] = dem_ca[1] = 0
    RONG = []
    MOT = [5.0]
    BANG = [3.0, 3.0, 3.0]
    AM = [-4.0, -9.0, -2.0]
    print('loc_hop_le(., 0, 10):')
    kiem_tra('rong', loc_hop_le(RONG, 0, 10), [])
    kiem_tra('mot phan tu', loc_hop_le(MOT, 0, 10), [5.0])
    kiem_tra('bang nhau', loc_hop_le(BANG, 0, 10), [3.0, 3.0, 3.0])
    kiem_tra('co so am', loc_hop_le([-4.0, -9.0, -2.0, 5.0], 0, 10), [5.0])
    kiem_tra('dung bang can', loc_hop_le([0.0, 10.0, 10.1], 0, 10), [0.0, 10.0])
    print('trung_binh:')
    kiem_tra('rong', trung_binh(RONG), None)
    kiem_tra('mot phan tu', trung_binh(MOT), 5.0)
    kiem_tra('bang nhau', trung_binh(BANG), 3.0)
    kiem_tra('co so am', trung_binh(AM), -5.0)
    print('do_lech_chuan:')
    kiem_tra('rong', do_lech_chuan(RONG), None)
    kiem_tra('mot phan tu', do_lech_chuan(MOT), 0.0)
    kiem_tra('bang nhau', do_lech_chuan(BANG), 0.0)
    kiem_tra('co so am', gan(do_lech_chuan(AM), math.sqrt(26 / 3)), True)
    kiem_tra('[2, 4, 4, 4, 5, 5, 7, 9] = 2',
             gan(do_lech_chuan([2, 4, 4, 4, 5, 5, 7, 9]), 2.0), True)
    print('dem_vuot_nguong(., 4):')
    kiem_tra('rong', dem_vuot_nguong(RONG, 4), 0)
    kiem_tra('mot phan tu', dem_vuot_nguong(MOT, 4), 1)
    kiem_tra('bang nhau, = nguong', dem_vuot_nguong([4.0, 4.0], 4), 0)
    kiem_tra('co so am, nguong -5', dem_vuot_nguong(AM, -5), 2)
    print('chuan_hoa:')
    kiem_tra('rong', chuan_hoa(RONG), [])
    kiem_tra('mot phan tu', chuan_hoa(MOT), [0.0])
    kiem_tra('[3, 3] mau so 0', chuan_hoa([3.0, 3.0]), [0.0, 0.0])
    kiem_tra('co so am', chuan_hoa(AM), [5 / 7, 0.0, 1.0])
    kiem_tra('[2, 4, 6]', chuan_hoa([2.0, 4.0, 6.0]), [0.0, 0.5, 1.0])
    goc = [2.0, 4.0, 6.0]
    chuan_hoa(goc)
    kiem_tra('khong sua dau vao', goc, [2.0, 4.0, 6.0])
    return tong_ket()


chay_kiem_thu()
