"""Bai 6.9 - Bo kiem thu hoi quy (22 ca) cho chuong trinh muc 5.10.2 + thong_ke;
cai ba loi (lech bien, sai don vi, khoi tao tich luy) va ghi ca nao bat duoc.

Chay    : python Chuong6_Bai6.9.py
"""


MA_NGUON = r'''
import os.path

PHAM_VI_HOP_LE = (-40.0, 200.0)      # do C
PHAN_CACH = ';'


def quy_doi_ve_do_c(gia_tri, don_vi):
    """Gia thiet: gia_tri la so thuc; don_vi la chuoi.
       Tra ve: gia tri quy doi ra do C, hoac None neu don vi khong
               nhan dang duoc."""
    dv = don_vi.strip().upper()
    if dv == 'C':
        return gia_tri
    if dv == 'F':
        return (gia_tri - 32) * 5 / 9
    if dv == 'K':
        return gia_tri - 273.15
    return None


def phan_tich_dong(dong, pham_vi=PHAM_VI_HOP_LE, phan_cach=PHAN_CACH):
    """Gia thiet: dong la mot chuoi da bo khoang trang hai dau.
       Tra ve: tuple (thoi_diem, nhiet_do_C) neu dong hop le,
               hoac tuple (None, ly_do) neu dong khong hop le."""
    truong = dong.split(phan_cach)
    if len(truong) < 3:
        return (None, 'thieu truong')
    thoi_diem = truong[0].strip()
    gia_tri_txt = truong[1].strip().replace(',', '.')
    don_vi = truong[2]
    if gia_tri_txt == '':
        return (None, 'o trong')
    try:
        gia_tri = float(gia_tri_txt)
    except ValueError:
        return (None, 'khong phai so')
    gia_tri = quy_doi_ve_do_c(gia_tri, don_vi)
    if gia_tri is None:
        return (None, 'don vi la')
    if not (pham_vi[0] <= gia_tri <= pham_vi[1]):
        return (None, 'ngoai pham vi vat ly')
    return (thoi_diem, gia_tri)


def doc_tep(ten_tep, pham_vi=PHAM_VI_HOP_LE, phan_cach=PHAN_CACH):
    """Gia thiet: ten_tep tro toi mot tep CSV co dong tieu de (dong 1).
       Tra ve: tuple (du_lieu, nhat_ky_loi) voi du_lieu la danh sach
               (thoi_diem, nhiet_do_C), nhat_ky_loi la danh sach
               (so_dong, noi_dung, ly_do).
       Gay ra FileNotFoundError neu tep khong ton tai."""
    if not os.path.exists(ten_tep):
        raise FileNotFoundError(f'Khong tim thay tep: {ten_tep}')
    du_lieu, nhat_ky, da_gap = [], [], set()
    with open(ten_tep, 'r', encoding='utf-8') as f:
        for so_dong, dong in enumerate(f, start=1):
            dong = dong.strip()
            if not dong or dong.startswith('#') or so_dong == 1:
                continue
            thoi_diem, gia_tri = phan_tich_dong(dong, pham_vi, phan_cach)
            if thoi_diem is None:
                nhat_ky.append((so_dong, dong, gia_tri))
                continue
            if thoi_diem in da_gap:
                nhat_ky.append((so_dong, dong, 'trung thoi diem'))
                continue
            da_gap.add(thoi_diem)
            du_lieu.append((thoi_diem, gia_tri))
    return du_lieu, nhat_ky


def in_bao_cao(du_lieu, nhat_ky, nguong):
    """Hieu ung phu: in bao cao thong ke va nhat ky loi ra man hinh."""
    gia_tri = [v for _, v in du_lieu]
    print(f'Dong hop le : {len(du_lieu)}')
    print(f'Dong bi loai: {len(nhat_ky)}')
    if gia_tri:
        vuot = sum(1 for v in gia_tri if v > nguong)
        print(f'Nho nhat    : {min(gia_tri):.2f} do C')
        print(f'Lon nhat    : {max(gia_tri):.2f} do C')
        print(f'Trung binh  : {sum(gia_tri)/len(gia_tri):.2f} do C')
        print(f'Vuot nguong : {vuot} lan')
    else:
        print('Khong co du lieu hop le')
    if nhat_ky:
        print('\nNhat ky dong bi loai:')
        for so_dong, noi_dung, ly_do in nhat_ky:
            print(f'  dong {so_dong:>4}: {ly_do:<22} | {noi_dung}')


def thong_ke(du_lieu, nguong):
    """Gia thiet: du_lieu la danh sach (thoi_diem, gia_tri).
       Tra ve: dict so_mau, nho_nhat, lon_nhat, trung_binh, vuot (so gia tri
               > nguong); None neu du_lieu rong."""
    if not du_lieu:
        return None
    tong = 0.0
    nho_nhat = lon_nhat = du_lieu[0][1]
    vuot = 0
    for _, v in du_lieu:
        tong += v
        if v < nho_nhat:
            nho_nhat = v
        if v > lon_nhat:
            lon_nhat = v
        if v > nguong:
            vuot += 1
    return {'so_mau': len(du_lieu), 'nho_nhat': nho_nhat, 'lon_nhat': lon_nhat,
            'trung_binh': tong / len(du_lieu), 'vuot': vuot}
'''

exec(MA_NGUON)


import math
import os

TEP_MAU = os.path.join('du_lieu', 'do_nhiet.csv')


def _gan(a, b):
    return a is not None and b is not None and math.isclose(a, b, abs_tol=1e-9)


def danh_sach_ca(m):
    """Tra ve danh sach (ten_ca, ham_khong_doi_so_tra_ve_True_neu_dat) cho
       khong gian ten m (dict chua cac ham can kiem thu)."""
    q, p, d, t = m['quy_doi_ve_do_c'], m['phan_tich_dong'], m['doc_tep'], m['thong_ke']
    ds = [('2026 08:00', 78.2), ('08:01', 96.4), ('08:02', 85.0)]
    return [
        ('quy_doi C giu nguyen',        lambda: q(78.2, 'C') == 78.2),
        ('quy_doi F 212 -> 100',        lambda: _gan(q(212, 'F'), 100.0)),
        ('quy_doi F 32 -> 0',           lambda: _gan(q(32, 'F'), 0.0)),
        ('quy_doi K 273.15 -> 0',       lambda: _gan(q(273.15, 'K'), 0.0)),
        ('quy_doi " f " chu thuong',    lambda: _gan(q(212, ' f '), 100.0)),
        ('quy_doi don vi la -> None',   lambda: q(50, 'R') is None),
        ('phan_tich hop le',            lambda: p('t;78.2;C') == ('t', 78.2)),
        ('phan_tich dau phay',          lambda: p('t;81,5;C') == ('t', 81.5)),
        ('phan_tich o trong',           lambda: p('t;;C') == (None, 'o trong')),
        ('phan_tich khong phai so',     lambda: p('t;LOI;C') == (None, 'khong phai so')),
        ('phan_tich thieu truong',      lambda: p('t;78.2') == (None, 'thieu truong')),
        ('BIEN pham vi -40 C hop le',   lambda: p('t;-40;C') == ('t', -40.0)),
        ('BIEN pham vi 200 C hop le',   lambda: p('t;200;C') == ('t', 200.0)),
        ('BIEN 200.1 C bi loai',        lambda: p('t;200.1;C')[0] is None),
        ('BIEN -40.1 C bi loai',        lambda: p('t;-40.1;C')[0] is None),
        ('BIEN 392 F = 200 C hop le',   lambda: p('t;392;F')[0] == 't'),
        ('doc_tep: 10 hop le, 7 loai',  lambda: tuple(map(len, d(TEP_MAU))) == (10, 7)),
        ('thong_ke thuong: max 96.4',   lambda: t(ds, 85.0)['lon_nhat'] == 96.4),
        ('thong_ke thuong: min 78.2',   lambda: t(ds, 85.0)['nho_nhat'] == 78.2),
        ('BIEN thong_ke 85.0 khong vuot', lambda: t(ds, 85.0)['vuot'] == 1),
        ('thong_ke day toan am: max -4', lambda: t([('a', -4.0), ('b', -9.0)], 0)['lon_nhat'] == -4.0),
        ('BIEN thong_ke rong -> None',  lambda: t([], 85.0) is None),
    ]


def chay_bo(m, in_chi_tiet=False):
    """Tra ve danh sach ten ca HONG (ngoai le trong ca cung tinh la HONG)."""
    hong = []
    for ten, ca in danh_sach_ca(m):
        try:
            dat = bool(ca())
        except Exception:
            dat = False
        if not dat:
            hong.append(ten)
        if in_chi_tiet:
            print(f"  {'DAT ' if dat else 'HONG'} | {ten}")
    return hong


DOT_BIEN = {
    'Lech bien: pham_vi[0] <= gia_tri thanh <':
        ('pham_vi[0] <= gia_tri', 'pham_vi[0] < gia_tri'),
    'Sai don vi: F->C dung 9/5 thay vi 5/9':
        ('(gia_tri - 32) * 5 / 9', '(gia_tri - 32) * 9 / 5'),
    'Khoi tao tich luy: nho_nhat = lon_nhat = 0.0':
        ('nho_nhat = lon_nhat = du_lieu[0][1]', 'nho_nhat = lon_nhat = 0.0'),
}


def thu_dot_bien():
    """Tra ve {ten_dot_bien: danh_sach_ca_hong}."""
    ket_qua = {}
    for ten, (cu, moi) in DOT_BIEN.items():
        assert MA_NGUON.count(cu) == 1, f'doan can thay phai duy nhat: {cu}'
        khong_gian = {}
        exec(MA_NGUON.replace(cu, moi), khong_gian)
        ket_qua[ten] = chay_bo(khong_gian)
    return ket_qua


if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    print('Ban dung: hong', chay_bo(globals()))
    for ten, ds_hong in thu_dot_bien().items():
        print(f'{ten}: {len(ds_hong)} ca hong -> {ds_hong}')
