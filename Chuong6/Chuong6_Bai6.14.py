"""Bai 6.14 -Thuc nghiem diem bien: cung kich ban kiem thu chay tren hai ma
danh_gia_dien_ap (yeu cau khong neu bien / neu ro bien).
Hai ma lan_1, lan_2 la MINH HOA - thay bang ma that nhan duoc.

Chay    : python Chuong6_Bai6.14.py
"""


CA_614 = [
    [220.0, 'DAT', 'thong thuong'],
    [150.0, 'THAP', 'thong thuong'],
    [260.0, 'CAO', 'thong thuong'],
    [198.0, 'DAT', 'BIEN = 90 %'],
    [197.9, 'THAP', 'BIEN ngay duoi 90 %'],
    [198.1, 'DAT', 'BIEN ngay tren 90 %'],
    [242.0, 'DAT', 'BIEN = 110 %'],
    [241.9, 'DAT', 'BIEN ngay duoi 110 %'],
    [242.1, 'CAO', 'BIEN ngay tren 110 %'],
]


def chay_ca(ham):
    """Tra ve danh sach [u, mong_doi, thuc_te, loai] cua cac ca HONG."""
    hong = []
    for u, mong_doi, loai in CA_614:
        thuc_te = ham(u)
        if thuc_te != mong_doi:
            hong.append([u, mong_doi, thuc_te, loai])
    return hong


def in_ket_qua(ten, ham):
    """Hieu ung phu: in so ca hong va tung ca hong cua ham."""
    hong = chay_ca(ham)
    print(f'{ten}: {len(hong)}/{len(CA_614)} ca hong')
    for u, mong_doi, thuc_te, loai in hong:
        print(f'   U = {u}: mong doi {mong_doi}, nhan {thuc_te}  ({loai})')


def danh_gia_dien_ap(u, u_dm=220.0):
    """Gia thiet: u, u_dm la so (V), u_dm > 0.
       Tra ve 'THAP' neu u < 90 % u_dm, 'CAO' neu u > 110 % u_dm, con lai
       'DAT' (dung bang 90 % hoac 110 % la DAT).
       So sanh u*100 voi 90*u_dm, 110*u_dm: voi u, u_dm nguyen (hoac co it
       chu so thap phan) hai tich duoc bieu dien chinh xac."""
    if u * 100 < 90 * u_dm:
        return 'THAP'
    if u * 100 > 110 * u_dm:
        return 'CAO'
    return 'DAT'


# ----- Ma nhan duoc lan 1 (nguyen van)
def danh_gia_dien_ap(u, u_dm=220.0):
    if u <= 0.9 * u_dm:
        return 'THAP'
    elif u >= 1.1 * u_dm:
        return 'CAO'
    return 'DAT'


lan_1 = danh_gia_dien_ap

# ----- Ma nhan duoc lan 2 (nguyen van)
def danh_gia_dien_ap(u, u_dm=220.0):
    """U < 90 % Udm -> THAP; U > 110 % Udm -> CAO; con lai (ke ca dung bang
       90 % va 110 %) -> DAT. Bien so sanh theo phan tram de tranh sai so."""
    phan_tram = u / u_dm * 100
    if phan_tram < 90:
        return 'THAP'
    if phan_tram > 110:
        return 'CAO'
    return 'DAT'


lan_2 = danh_gia_dien_ap


if __name__ == '__main__':
    in_ket_qua('Lan 1 (khong neu bien)', lan_1)
    in_ket_qua('Lan 2 (neu ro bien)', lan_2)
    in_ket_qua('Ban da sua', danh_gia_dien_ap)
