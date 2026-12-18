"""Bai 4.5 - Tach chuong trinh tinh tien dien thanh ham (bang 4.2) + kiem thu.

Ham     : tinh_san_luong, tien_truoc_thue, tinh_thue, lap_hoa_don, in_hoa_don.
Chay    : python Chuong4_Bai4.5.py  (chay kich ban kiem thu, in mot hoa don)
"""


BANG_GIA = [[50, 1806], [50, 1866], [100, 2167]]   # [so kWh cua bac, don gia]
DON_GIA_BAC_CUOI = 2729                            # bac 4: moi kWh con lai


def tinh_san_luong(cs_dau, cs_cuoi):
    """Gia thiet: cs_dau, cs_cuoi la so nguyen khong am.
       Tra ve: cs_cuoi - cs_dau (kWh); None neu cs_cuoi < cs_dau.
       Hieu ung phu: khong co."""
    if cs_cuoi < cs_dau:
        return None
    return cs_cuoi - cs_dau


def tien_truoc_thue(kwh, bang_gia):
    """Gia thiet: kwh nguyen >= 0; bang_gia la danh sach [so_kwh_cua_bac,
       don_gia] cua cac bac co gioi han, theo thu tu bac.
       Tra ve: tien dien truoc thue (dong, so nguyen); phan dien nang vuot
               moi bac trong bang tinh theo DON_GIA_BAC_CUOI.
       Hieu ung phu: khong co."""
    con = kwh
    tien = 0
    for so_kwh_bac, don_gia in bang_gia:
        b = min(con, so_kwh_bac)
        tien += b * don_gia
        con -= b
    tien += con * DON_GIA_BAC_CUOI
    return tien


def tinh_thue(tien, thue_suat=0.08):
    """Gia thiet: tien >= 0; 0 <= thue_suat <= 1.
       Tra ve: tien * thue_suat. Hieu ung phu: khong co."""
    return tien * thue_suat


def lap_hoa_don(cs_dau, cs_cuoi, bang_gia):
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


def in_hoa_don(cs_dau, cs_cuoi, bang_gia):
    """Hieu ung phu: in hoa don ra man hinh. Tra ve None."""
    print(lap_hoa_don(cs_dau, cs_cuoi, bang_gia))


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


CA_TIEN = [[0, 0], [50, 90300], [51, 92166], [100, 183600], [200, 400300],
           [250, 536750]]


def chay_kiem_thu():
    """Chay toan bo kich ban; tra ve so ca hong."""
    dem_ca[0] = dem_ca[1] = 0
    print('tinh_san_luong:')
    kiem_tra('1000 -> 1250', tinh_san_luong(1000, 1250), 250)
    kiem_tra('bang nhau', tinh_san_luong(1000, 1000), 0)
    kiem_tra('cuoi < dau -> None', tinh_san_luong(1050, 1000), None)
    print('tien_truoc_thue:')
    for kwh, mong_doi in CA_TIEN:
        kiem_tra(f'kwh = {kwh}', tien_truoc_thue(kwh, BANG_GIA), mong_doi)
    print('tinh_thue:')
    kiem_tra('mac dinh 8 %', tinh_thue(536750), 42940.0)
    kiem_tra('thue suat 10 %', tinh_thue(1000, 0.1), 100.0)
    print('lap_hoa_don:')
    kiem_tra('dong cuoi = tong cong', lap_hoa_don(1000, 1250, BANG_GIA).split('\n')[-1],
             'Tong cong : 579,690 dong')
    kiem_tra('cuoi < dau', lap_hoa_don(1050, 1000, BANG_GIA),
             'Loi du lieu: chi so cuoi nho hon chi so dau')
    return tong_ket()


chay_kiem_thu()
print()
in_hoa_don(1000, 1250, BANG_GIA)
