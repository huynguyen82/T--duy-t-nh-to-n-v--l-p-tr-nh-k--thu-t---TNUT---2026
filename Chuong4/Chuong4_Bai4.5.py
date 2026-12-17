"""Bai 4.5 - Tach chuong trinh tinh tien dien thanh ham (bang 4.2) + kiem thu.

Ham     : tinh_san_luong, tien_truoc_thue, tinh_thue, lap_hoa_don, in_hoa_don.
Chay    : python Chuong4_Bai4.5.py  (chay kich ban kiem thu, in mot hoa don)
"""


import math

BANG_GIA = [(50, 1806), (50, 1866), (100, 2167), (math.inf, 2729)]


def tinh_san_luong(cs_dau, cs_cuoi):
    """Gia thiet: cs_dau, cs_cuoi la so nguyen khong am.
       Tra ve: cs_cuoi - cs_dau (kWh); None neu cs_cuoi < cs_dau.
       Hieu ung phu: khong co."""
    if cs_cuoi < cs_dau:
        return None
    return cs_cuoi - cs_dau


def tien_truoc_thue(kwh, bang_gia=BANG_GIA):
    """Gia thiet: kwh nguyen >= 0; bang_gia la danh sach (so_kwh_cua_bac,
       don_gia) theo thu tu bac, bac cuoi co so_kwh = math.inf.
       Tra ve: tien dien truoc thue (dong, so nguyen).
       Hieu ung phu: khong co."""
    con, tien = kwh, 0
    for so_kwh_bac, don_gia in bang_gia:
        b = min(con, so_kwh_bac)
        tien += b * don_gia
        con -= b
    return int(tien)


def tinh_thue(tien, thue_suat=0.08):
    """Gia thiet: tien >= 0; 0 <= thue_suat <= 1.
       Tra ve: tien * thue_suat. Hieu ung phu: khong co."""
    return tien * thue_suat


def lap_hoa_don(cs_dau, cs_cuoi, bang_gia=BANG_GIA):
    """Tra ve: chuoi hoa don nhieu dong, hoac thong bao loi du lieu."""
    kwh = tinh_san_luong(cs_dau, cs_cuoi)
    if kwh is None:
        return 'Loi du lieu: chi so cuoi nho hon chi so dau'
    tien = tien_truoc_thue(kwh, bang_gia)
    thue = tinh_thue(tien)
    return (f'Dien nang : {kwh} kWh\n'
            f'Tien dien : {tien:,} dong\n'
            f'Thue VAT  : {round(thue):,} dong\n'
            f'Tong cong : {round(tien + thue):,} dong')


def in_hoa_don(cs_dau, cs_cuoi, bang_gia=BANG_GIA):
    """Hieu ung phu: in hoa don ra man hinh. Tra ve None."""
    print(lap_hoa_don(cs_dau, cs_cuoi, bang_gia))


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


CA_TIEN = [(0, 0), (50, 90300), (51, 92166), (100, 183600), (200, 400300),
           (250, 536750)]


def chay_kiem_thu(ham_tien=tien_truoc_thue):
    """Chay toan bo kich ban; tra ve so ca hong."""
    _ket_qua['dat'] = _ket_qua['hong'] = 0
    print('tinh_san_luong:')
    kiem_tra('1000 -> 1250', tinh_san_luong(1000, 1250), 250)
    kiem_tra('bang nhau', tinh_san_luong(1000, 1000), 0)
    kiem_tra('cuoi < dau -> None', tinh_san_luong(1050, 1000), None)
    print('tien_truoc_thue:')
    for kwh, mong_doi in CA_TIEN:
        kiem_tra(f'kwh = {kwh}', ham_tien(kwh), mong_doi)
    print('tinh_thue:')
    kiem_tra('mac dinh 8 %', tinh_thue(536750), 42940.0)
    kiem_tra('thue suat 10 %', tinh_thue(1000, 0.1), 100.0)
    print('lap_hoa_don:')
    kiem_tra('dong tong cong', lap_hoa_don(1000, 1250).splitlines()[-1],
             'Tong cong : 579,690 dong')
    return tong_ket()


if __name__ == '__main__':
    chay_kiem_thu()
    print()
    in_hoa_don(1000, 1250)
