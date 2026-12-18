"""Bai 6.9 - Bo kiem thu hoi quy (22 ca) cho chuong trinh muc 5.10.2 + thong_ke;
cai ba loi (lech bien, sai don vi, khoi tao tich luy) va ghi ca nao bat duoc.

Chay    : python Chuong6_Bai6.9.py
"""


import math
import os

import xu_ly_6_9 as dung
import xu_ly_6_9_lech_bien as lech_bien
import xu_ly_6_9_sai_don_vi as sai_don_vi
import xu_ly_6_9_khoi_tao as khoi_tao

TEP_MAU = os.path.join('du_lieu', 'do_nhiet.csv')


def gan(a, b):
    """Tra ve True neu a, b deu khac None va bang nhau (sai so 1e-9)."""
    return a is not None and b is not None and math.isclose(a, b, abs_tol=1e-9)


def chay_bo(m):
    """Chay 22 ca tren module m. Tra ve danh sach [ten_ca, dat]."""
    q = m.quy_doi_ve_do_c
    p = m.phan_tich_dong
    t = m.thong_ke
    ds = [('08:00', 78.2), ('08:01', 96.4), ('08:02', 85.0)]
    du_lieu, nhat_ky = m.doc_tep(TEP_MAU)
    return [
        ['quy_doi C giu nguyen',          q(78.2, 'C') == 78.2],
        ['quy_doi F 212 -> 100',          gan(q(212, 'F'), 100.0)],
        ['quy_doi F 32 -> 0',             gan(q(32, 'F'), 0.0)],
        ['quy_doi K 273.15 -> 0',         gan(q(273.15, 'K'), 0.0)],
        ['quy_doi " f " chu thuong',      gan(q(212, ' f '), 100.0)],
        ['quy_doi don vi la -> None',     q(50, 'R') is None],
        ['phan_tich hop le',              p('t;78.2;C') == ('t', 78.2)],
        ['phan_tich dau phay',            p('t;81,5;C') == ('t', 81.5)],
        ['phan_tich o trong',             p('t;;C') == (None, 'o trong')],
        ['phan_tich khong phai so',       p('t;LOI;C') == (None, 'khong phai so')],
        ['phan_tich thieu truong',        p('t;78.2') == (None, 'thieu truong')],
        ['BIEN pham vi -40 C hop le',     p('t;-40;C') == ('t', -40.0)],
        ['BIEN pham vi 200 C hop le',     p('t;200;C') == ('t', 200.0)],
        ['BIEN 200.1 C bi loai',          p('t;200.1;C')[0] is None],
        ['BIEN -40.1 C bi loai',          p('t;-40.1;C')[0] is None],
        ['BIEN 392 F = 200 C hop le',     p('t;392;F')[0] == 't'],
        ['doc_tep: 10 hop le, 7 loai',    len(du_lieu) == 10 and len(nhat_ky) == 7],
        ['thong_ke thuong: max 96.4',     t(ds, 85.0)['lon_nhat'] == 96.4],
        ['thong_ke thuong: min 78.2',     t(ds, 85.0)['nho_nhat'] == 78.2],
        ['BIEN thong_ke 85.0 khong vuot', t(ds, 85.0)['vuot'] == 1],
        ['thong_ke day toan am: max -4',
         t([('a', -4.0), ('b', -9.0)], 0)['lon_nhat'] == -4.0],
        ['BIEN thong_ke rong -> None',    t([], 85.0) is None],
    ]


def ten_ca_hong(ket_qua):
    """Tra ve danh sach ten cac ca co dat == False."""
    hong = []
    for ten, dat in ket_qua:
        if not dat:
            hong.append(ten)
    return hong


if __name__ == '__main__':
    print('Ban dung: hong', ten_ca_hong(chay_bo(dung)))
    print('Lech bien : hong', ten_ca_hong(chay_bo(lech_bien)))
    print('Sai don vi: hong', ten_ca_hong(chay_bo(sai_don_vi)))
    print('Khoi tao  : hong', ten_ca_hong(chay_bo(khoi_tao)))
