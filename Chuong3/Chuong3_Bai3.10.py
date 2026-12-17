"""Bai 3.10 (TL2-TH2) - Phan loai trang thai dong co DC-01 va thong ke.

Dau vao : danh sach 17 lan do (thoi diem, T, I, V) cho san; I_dm = 50 A.
Dau ra  : trang thai tung lan do; so lan moi trang thai; hai ca bien.
Tep kem : Chuong3_Bai3.10_BangTra.py, Chuong3_Bai3.10_PhieuCaBien.md
Chay    : python Chuong3_Bai3.10.py
"""


I_DM = 50.0                                       # A

# (thoi diem, T do C, I A, V mm/s) - 17 dong hop le cua tep mau bai 1.10
DU_LIEU_DO = [
    ('08:00', 78.2, 45.0, 2.8), ('08:01', 79.0, 46.2, 3.0),
    ('08:02', 80.0, 47.5, 3.1), ('08:03', 81.5, 48.0, 3.4),
    ('08:05', 83.9, 49.5, 3.9), ('08:07', 86.4, 51.0, 4.4),
    ('08:08', 88.0, 52.6, 4.5), ('08:10', 91.2, 58.3, 4.9),
    ('08:11', 93.5, 60.2, 5.6), ('08:12', 95.0, 61.0, 6.0),
    ('08:13', 96.4, 61.8, 6.5), ('08:14', 97.8, 62.5, 7.2),
    ('08:15', 94.1, 58.0, 6.1), ('08:16', 90.3, 54.2, 5.2),
    ('08:17', 87.6, 50.1, 4.6), ('08:18', 84.0, 47.9, 4.0),
    ('08:19', 121.5, 76.0, 7.4),
]


TRANG_THAI = ('BINH THUONG', 'THEO DOI', 'CANH BAO', 'SU CO')


def phan_loai(t, i, v, i_dm=I_DM):
    """Gia thiet: t, i, v la so thuc; i_dm > 0.
       Tra ve: mot trong TRANG_THAI theo quy tac uu tien muc 3.1.4
               (cac nguong dung so sanh ngat >).
       Hieu ung phu: khong co."""
    if t > 120 or i > 1.5 * i_dm:
        return 'SU CO'
    elif t > 95 or i > 1.2 * i_dm or v > 7.1:
        return 'CANH BAO'
    elif t > 80 or v > 4.5:
        return 'THEO DOI'
    else:
        return 'BINH THUONG'


def thong_ke_trang_thai(du_lieu):
    """Tra ve: (danh sach (thoi_diem, trang_thai), dict dem theo trang thai).
       Hieu ung phu: khong co."""
    dem = {tt: 0 for tt in TRANG_THAI}
    ket_qua = []
    for thoi_diem, t, i, v in du_lieu:          # for tren danh sach: luon dung
        tt = phan_loai(t, i, v)
        dem[tt] += 1
        ket_qua.append((thoi_diem, tt))
    return ket_qua, dem


if __name__ == '__main__':
    ket_qua, dem = thong_ke_trang_thai(DU_LIEU_DO)
    for thoi_diem, tt in ket_qua:
        print(thoi_diem, tt)
    for tt in TRANG_THAI:
        print(f'{tt:<12}: {dem[tt]} lan')
    print('Ca bien B1 (95, 50, 3):', phan_loai(95.0, 50.0, 3.0))
    print('Ca bien B2 (70, 60, 2):', phan_loai(70.0, 60.0, 2.0))
