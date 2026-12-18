"""Bai 6.5 - Nam tinh huong bang 6.4: moi tinh huong hai phien ban (tra ve None /
gay ngoai le) va ma phia nguoi goi.

Chay    : python Chuong6_Bai6.5.py
"""


import math
import os

BANG_HE_SO = {'Cu': 0.0175, 'Al': 0.028}       # dien tro suat, ohm.mm2/m


# --- 1. danh sach rong
def trung_binh_none(ds):
    if len(ds) == 0:
        return None
    return sum(ds) / len(ds)


def trung_binh_loi(ds):
    if len(ds) == 0:
        raise ValueError('Danh sach rong, khong co trung binh')
    return sum(ds) / len(ds)


# --- 2. tra bang khong thay khoa
def tra_he_so_none(ma):
    return BANG_HE_SO.get(ma)


def tra_he_so_loi(ma):
    if ma not in BANG_HE_SO:
        raise KeyError(f'Khong co vat lieu "{ma}"')
    return BANG_HE_SO[ma]


# --- 3. tham so sai kieu
def cong_suat_3pha_none(u, i, cos):
    for x in [u, i, cos]:
        if type(x) != int and type(x) != float:
            return None
    return math.sqrt(3) * u * i * cos / 1000


def cong_suat_3pha_loi(u, i, cos):
    for ten, x in [['u', u], ['i', i], ['cos', cos]]:
        if type(x) != int and type(x) != float:
            raise TypeError(f'{ten} phai la so, nhan {type(x)}')
    return math.sqrt(3) * u * i * cos / 1000


# --- 4. tep khong ton tai
def doc_tep_none(ten):
    if not os.path.exists(ten):
        return None
    with open(ten, encoding='utf-8') as f:
        return f.read()


def doc_tep_loi(ten):
    with open(ten, encoding='utf-8') as f:     # tu gay FileNotFoundError
        return f.read()


# --- 5. ngoai mien xac dinh
def goc_lech_pha_none(cos):
    if not -1 <= cos <= 1:
        return None
    return math.degrees(math.acos(cos))


def goc_lech_pha_loi(cos):
    if not -1 <= cos <= 1:
        raise ValueError(f'cos phi = {cos} ngoai [-1; 1]')
    return math.degrees(math.acos(cos))


def goi_1_none(ds):
    tb = trung_binh_none(ds)
    if tb is None:
        return 'khong co du lieu'
    return f'TB = {tb:.2f}'


def goi_1_loi(ds):
    try:
        return f'TB = {trung_binh_loi(ds):.2f}'
    except ValueError:
        return 'khong co du lieu'


def goi_2_none(ma):
    k = tra_he_so_none(ma)
    if k is None:
        return f'chua co du lieu vat lieu {ma}'
    return f'rho = {k}'


def goi_2_loi(ma):
    try:
        return f'rho = {tra_he_so_loi(ma)}'
    except KeyError:
        return f'chua co du lieu vat lieu {ma}'


def goi_3_none(u):
    p = cong_suat_3pha_none(u, 10, 0.85)
    if p is None:
        return 'LOI: tham so sai kieu'
    return f'P = {p:.2f} kW'


def goi_3_loi(u):
    return f'P = {cong_suat_3pha_loi(u, 10, 0.85):.2f} kW'   # loi lap trinh: de no lo ra


def goi_4_none(ten):
    nd = doc_tep_none(ten)
    if nd is None:
        return f'LOI: khong tim thay {ten}'
    return f'{len(nd)} ky tu'


def goi_4_loi(ten):
    try:
        return f'{len(doc_tep_loi(ten))} ky tu'
    except FileNotFoundError:
        return f'LOI: khong tim thay {ten}'


def goi_5_none(cos):
    g = goc_lech_pha_none(cos)
    if g is None:
        return 'LOI: cos phi ngoai mien'
    return f'phi = {g:.1f} do'


def goi_5_loi(cos):
    try:
        return f'phi = {goc_lech_pha_loi(cos):.1f} do'
    except ValueError as e:
        return f'LOI: {e}'


if __name__ == '__main__':
    print(goi_1_none([]), '|', goi_1_loi([]))
    print(goi_2_none('Fe'), '|', goi_2_loi('Fe'))
    print(goi_4_none('khong_co.txt'), '|', goi_4_loi('khong_co.txt'))
    print(goi_5_none(1.2), '|', goi_5_loi(1.2))
    try:
        goi_3_loi('380')
    except TypeError as e:
        print('goi_3_loi:', e)
