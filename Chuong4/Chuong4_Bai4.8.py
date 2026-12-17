"""Bai 4.8 - Nhom ham chuyen doi don vi (C<->F, kW<->hp, mm2->m2) + kiem thu.

Chay    : python Chuong4_Bai4.8.py
"""


import math

KW_MOT_HP = 0.745699872          # kW / hp (ma luc co hoc)
M2_MOT_MM2 = 1e-6                # m2 / mm2


def do_c_sang_f(c):
    """Gia thiet: c la nhiet do (do C). Tra ve nhiet do (do F)."""
    return c * 9 / 5 + 32


def do_f_sang_c(f):
    """Gia thiet: f la nhiet do (do F). Tra ve nhiet do (do C)."""
    return (f - 32) * 5 / 9


def kw_sang_hp(kw):
    """Gia thiet: kw la cong suat (kW). Tra ve cong suat (hp co hoc)."""
    return kw / KW_MOT_HP


def hp_sang_kw(hp):
    """Gia thiet: hp la cong suat (hp co hoc). Tra ve cong suat (kW)."""
    return hp * KW_MOT_HP


def mm2_sang_m2(mm2):
    """Gia thiet: mm2 la dien tich (mm2). Tra ve dien tich (m2)."""
    return mm2 * M2_MOT_MM2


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


def gan(a, b):
    return math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-12)


def chay_kiem_thu():
    """Moi ham: mot ca thong thuong, mot ca gia tri 0. Tra ve so ca hong."""
    _ket_qua['dat'] = _ket_qua['hong'] = 0
    kiem_tra('do_c_sang_f(100) = 212', do_c_sang_f(100), 212.0)
    kiem_tra('do_c_sang_f(0) = 32', do_c_sang_f(0), 32.0)
    kiem_tra('do_f_sang_c(212) = 100', do_f_sang_c(212), 100.0)
    kiem_tra('do_f_sang_c(0) ~ -17.78', gan(do_f_sang_c(0), -160 / 9), True)
    kiem_tra('F->C(C->F(37.5)) ~ 37.5 (isclose)',
             math.isclose(do_f_sang_c(do_c_sang_f(37.5)), 37.5), True)
    kiem_tra('kw_sang_hp(0.7457) ~ 1.0', gan(kw_sang_hp(0.7457), 1.0), True)
    kiem_tra('kw_sang_hp(0) = 0', kw_sang_hp(0), 0.0)
    kiem_tra('hp_sang_kw(1) = 0.745699872', hp_sang_kw(1), KW_MOT_HP)
    kiem_tra('hp_sang_kw(0) = 0', hp_sang_kw(0), 0.0)
    kiem_tra('mm2_sang_m2(2.5) = 2.5e-6', gan(mm2_sang_m2(2.5), 2.5e-6), True)
    kiem_tra('mm2_sang_m2(0) = 0', mm2_sang_m2(0), 0.0)
    return tong_ket()


if __name__ == '__main__':
    chay_kiem_thu()
