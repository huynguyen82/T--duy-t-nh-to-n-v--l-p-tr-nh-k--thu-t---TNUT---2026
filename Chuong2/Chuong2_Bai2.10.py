"""Bai 2.10 (TH1) - Chuong trinh tinh chi so ky thuat cua dong co dien DC-01.

Dau vao : U (V), I (A), cos(phi), I_dm (A), T (do C) - nhap tu ban phim.
Dau ra  : P (kW), S (kVA), he so tai (%), du tru nhiet toi 95 do C;
          hoac danh sach loi du lieu.
Tep kem : Chuong2_Bai2.10_ThiNghiemSaiSo.py, Chuong2_Bai2.10_PhieuThiNghiem.md
Chay    : python Chuong2_Bai2.10.py  (Enter o moi cau hoi = dung gia tri mau)
"""


import math

CAN3 = math.sqrt(3)
NGUONG_CANH_BAO_T = 95.0       # do C - nguong gia dinh cua giao trinh


def kiem_tra_hop_le(u, i, cos_phi, i_dm, t):
    """Tra ve: danh sach chuoi mo ta cac dieu kien hop le bi vi pham
               (danh sach rong neu du lieu hop le).
       Hieu ung phu: khong co."""
    loi = []
    if u <= 0:
        loi.append('Dien ap U phai lon hon 0')
    if i < 0:
        loi.append('Dong dien I khong duoc am')
    if not 0 <= cos_phi <= 1:
        loi.append('He so cong suat phai thuoc doan [0; 1]')
    if i_dm <= 0:
        loi.append('Dong dinh muc phai lon hon 0')
    if not -40 <= t <= 200:
        loi.append('Nhiet do ngoai pham vi do [-40; 200] do C')
    return loi


def tinh_chi_so(u, i, cos_phi, i_dm, t):
    """Gia thiet: du lieu da qua kiem_tra_hop_le.
       Tra ve: dict cac chi so P (kW), S (kVA), he_so_tai (%),
               du_tru_nhiet (do C).
       Hieu ung phu: khong co."""
    return {
        'P': CAN3 * u * i * cos_phi / 1000,
        'S': CAN3 * u * i / 1000,
        'he_so_tai': i / i_dm * 100,
        'du_tru_nhiet': NGUONG_CANH_BAO_T - t,
    }


def bao_cao(cs):
    """Tra ve chuoi bao cao nhieu dong, moi ket qua kem don vi."""
    return (f"Cong suat tac dung P : {cs['P']:8.2f} kW\n"
            f"Cong suat bieu kien S: {cs['S']:8.2f} kVA\n"
            f"He so tai            : {cs['he_so_tai']:8.1f} %\n"
            f"Du tru nhiet toi 95 C: {cs['du_tru_nhiet']:8.1f} do C")


def hoi(loi_nhac):
    """Doc mot dong tu ban phim; tra ve '' neu khong con du lieu vao."""
    try:
        return input(loi_nhac).strip()
    except EOFError:
        return ''


if __name__ == '__main__':
    def nhap(loi_nhac, mac_dinh):
        s = hoi(f'{loi_nhac} [{mac_dinh}]: ')
        return float(s) if s else mac_dinh

    u = nhap('Dien ap day U (V)', 380.0)
    i = nhap('Dong dien I (A)', 50.0)
    cos_phi = nhap('He so cong suat cos(phi)', 0.85)
    i_dm = nhap('Dong dinh muc I_dm (A)', 50.0)
    t = nhap('Nhiet do cuon day T (do C)', 88.0)
    loi = kiem_tra_hop_le(u, i, cos_phi, i_dm, t)
    if loi:
        print('Du lieu khong hop le:')
        for dong in loi:
            print('  -', dong)
    else:
        print(bao_cao(tinh_chi_so(u, i, cos_phi, i_dm, t)))
