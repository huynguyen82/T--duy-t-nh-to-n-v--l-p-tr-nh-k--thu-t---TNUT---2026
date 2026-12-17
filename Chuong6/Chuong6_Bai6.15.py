"""Bai 6.15 - So sanh bo ca kiem thu tu viet va bo ca cong cu de xuat (MINH HOA)
cho chon_tiet_dien: so ca, so ca bien, khac biet, so phien ban loi bat duoc.

Chay    : python Chuong6_Bai6.15.py
"""


BO_TU_VIET = [(10, 1.5), (18, 1.5), (18.1, 2.5), (24, 2.5), (24.1, 4),
              (31, 4), (31.1, 6), (39, 6), (39.1, 10), (54, 10), (54.1, None),
              (100, None), (0, 'ValueError'), (-5, 'ValueError')]

# MINH HOA - thay bang bo ca that do cong cu de xuat
BO_CONG_CU = [(5, 1.5), (20, 2.5), (30, 4), (35, 6), (50, 10), (60, None),
              (-1, 'ValueError'), (0, 'ValueError'), (18, 1.5)]

MOC = (18, 24, 31, 39, 54)


def la_ca_bien(i_lv):
    """Ca bien: dung bang moc, cach moc <= 0.1 A, hoac i_lv = 0."""
    return i_lv == 0 or any(abs(i_lv - m) <= 0.1 + 1e-9 for m in MOC)


BANG = [(1.5, 18), (2.5, 24), (4, 31), (6, 39), (10, 54)]


def dung(i_lv):
    if i_lv <= 0:
        raise ValueError
    for td, ic in BANG:
        if ic >= i_lv:
            return td
    return None


def sai_dong_2(i_lv):                    # go nham bang: 2.5 mm2 -> 25 A
    if i_lv <= 0:
        raise ValueError
    for td, ic in [(1.5, 18), (2.5, 25), (4, 31), (6, 39), (10, 54)]:
        if ic >= i_lv:
            return td
    return None


def lech_bien_mot_moc(i_lv):             # dung > rieng o moc 39 A
    if i_lv <= 0:
        raise ValueError
    for td, ic in BANG:
        if (ic > i_lv) if ic == 39 else (ic >= i_lv):
            return td
    return None


def lech_bien(i_lv):                     # > thay cho >=
    if i_lv <= 0:
        raise ValueError
    for td, ic in BANG:
        if ic > i_lv:
            return td
    return None


def thieu_kiem_tra_am(i_lv):             # quen kiem tra i_lv <= 0
    for td, ic in BANG:
        if ic >= i_lv:
            return td
    return None


def nhan_ca_bang_0(i_lv):                # dung < 0 thay cho <= 0
    if i_lv < 0:
        raise ValueError
    return dung(i_lv) if i_lv > 0 else 1.5


def sai_dong_cuoi(i_lv):                 # nhap sai bang: 10 mm2 -> 45 A
    if i_lv <= 0:
        raise ValueError
    for td, ic in [(1.5, 18), (2.5, 24), (4, 31), (6, 39), (10, 45)]:
        if ic >= i_lv:
            return td
    return None


def ngoai_bang_tra_lon_nhat(i_lv):       # > 54 A tra ve 10 thay vi None
    r = dung(i_lv)
    return 10 if r is None else r


PHIEN_BAN_LOI = [lech_bien, lech_bien_mot_moc, sai_dong_2, thieu_kiem_tra_am,
                 nhan_ca_bang_0, sai_dong_cuoi,
                 ngoai_bang_tra_lon_nhat]


def bat_duoc(bo, ham):
    for i_lv, mong_doi in bo:
        try:
            kq = ham(i_lv)
        except ValueError:
            kq = 'ValueError'
        if kq != mong_doi:
            return True
    return False


if __name__ == '__main__':
    for ham in PHIEN_BAN_LOI:
        print(f'{ham.__name__:<26} tu viet: {bat_duoc(BO_TU_VIET, ham)!s:<6}'
              f' cong cu: {bat_duoc(BO_CONG_CU, ham)}')
