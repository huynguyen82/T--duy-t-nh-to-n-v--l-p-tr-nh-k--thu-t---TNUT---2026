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
    return [v for v in so_lieu if can_duoi <= v <= can_tren]


def trung_binh(so_lieu):
    """Gia thiet: so_lieu la danh sach so.
       Tra ve: trung binh cong; None neu danh sach rong."""
    if not so_lieu:
        return None
    return sum(so_lieu) / len(so_lieu)


def do_lech_chuan(so_lieu):
    """Gia thiet: so_lieu la danh sach so.
       Tra ve: do lech chuan TONG THE sqrt(sum((v - tb)**2) / n);
               None neu danh sach rong; 0.0 neu mot phan tu."""
    tb = trung_binh(so_lieu)
    if tb is None:
        return None
    return math.sqrt(sum((v - tb) ** 2 for v in so_lieu) / len(so_lieu))


def dem_vuot_nguong(so_lieu, nguong):
    """Tra ve: so phan tu > nguong (bang nguong khong tinh); rong -> 0."""
    return sum(1 for v in so_lieu if v > nguong)


def chuan_hoa(so_lieu):
    """Gia thiet: so_lieu la danh sach so.
       Tra ve: danh sach MOI, phan tu (v - min) / (max - min);
               rong -> []; neu max == min (mau so 0) -> moi phan tu 0.0.
       Hieu ung phu: khong co."""
    if not so_lieu:
        return []
    nho, lon = min(so_lieu), max(so_lieu)
    if lon == nho:
        return [0.0] * len(so_lieu)
    return [(v - nho) / (lon - nho) for v in so_lieu]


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


def gan(a, b, tol=1e-9):
    """So sanh hai so (hoac None) co dung sai."""
    if a is None or b is None:
        return a is b
    return math.isclose(a, b, abs_tol=tol)


def chay_kiem_thu():
    """Chay kich ban; tra ve so ca hong."""
    _ket_qua['dat'] = _ket_qua['hong'] = 0
    RONG, MOT, BANG, AM = [], [5.0], [3.0, 3.0, 3.0], [-4.0, -9.0, -2.0]
    print('loc_hop_le(., 0, 10):')
    kiem_tra('rong', loc_hop_le(RONG, 0, 10), [])
    kiem_tra('mot phan tu', loc_hop_le(MOT, 0, 10), [5.0])
    kiem_tra('bang nhau', loc_hop_le(BANG, 0, 10), [3.0, 3.0, 3.0])
    kiem_tra('co so am', loc_hop_le(AM + [5.0], 0, 10), [5.0])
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


if __name__ == '__main__':
    chay_kiem_thu()
