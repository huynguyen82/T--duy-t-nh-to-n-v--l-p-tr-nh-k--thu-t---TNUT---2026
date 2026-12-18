"""Bai 3.10 (TL2-TH2) - Phan loai trang thai dong co DC-01 va thong ke.

Dau vao : danh sach 17 lan do [thoi diem, T, I, V] cho san; I_dm = 50 A.
Dau ra  : trang thai tung lan do; so lan moi trang thai; hai ca bien.
Tep kem : Chuong3_Bai3.10_BangTra.py, Chuong3_Bai3.10_PhieuCaBien.md
Chay    : python Chuong3_Bai3.10.py
"""


I_DM = 50.0                                       # A

# Moi phan tu: [thoi diem, T (do C), I (A), V (mm/s)]
# 17 dong hop le cua tep mau bai 1.10
DU_LIEU_DO = [
    ['08:00', 78.2, 45.0, 2.8], ['08:01', 79.0, 46.2, 3.0],
    ['08:02', 80.0, 47.5, 3.1], ['08:03', 81.5, 48.0, 3.4],
    ['08:05', 83.9, 49.5, 3.9], ['08:07', 86.4, 51.0, 4.4],
    ['08:08', 88.0, 52.6, 4.5], ['08:10', 91.2, 58.3, 4.9],
    ['08:11', 93.5, 60.2, 5.6], ['08:12', 95.0, 61.0, 6.0],
    ['08:13', 96.4, 61.8, 6.5], ['08:14', 97.8, 62.5, 7.2],
    ['08:15', 94.1, 58.0, 6.1], ['08:16', 90.3, 54.2, 5.2],
    ['08:17', 87.6, 50.1, 4.6], ['08:18', 84.0, 47.9, 4.0],
    ['08:19', 121.5, 76.0, 7.4],
]

dem_binh_thuong = 0
dem_theo_doi = 0
dem_canh_bao = 0
dem_su_co = 0
for thoi_diem, t, i, v in DU_LIEU_DO:     # for tren danh sach: luon dung
    if t > 120 or i > 1.5 * I_DM:
        trang_thai = 'SU CO'
    elif t > 95 or i > 1.2 * I_DM or v > 7.1:
        trang_thai = 'CANH BAO'
    elif t > 80 or v > 4.5:
        trang_thai = 'THEO DOI'
    else:
        trang_thai = 'BINH THUONG'
    if trang_thai == 'BINH THUONG':
        dem_binh_thuong += 1
    elif trang_thai == 'THEO DOI':
        dem_theo_doi += 1
    elif trang_thai == 'CANH BAO':
        dem_canh_bao += 1
    else:
        dem_su_co += 1
    print(f'{thoi_diem}  T={t:6.1f}  I={i:5.1f}  V={v:4.1f}  -> {trang_thai}')

print()
print(f'BINH THUONG : {dem_binh_thuong:>2} lan')
print(f'THEO DOI    : {dem_theo_doi:>2} lan')
print(f'CANH BAO    : {dem_canh_bao:>2} lan')
print(f'SU CO       : {dem_su_co:>2} lan')

print()
# Hai ca bien tu viet: [ten, T, I, V, ket qua du kien]
CA_BIEN = [['B1', 95.0, 50.0, 3.0, 'THEO DOI'],
           ['B2', 70.0, 60.0, 2.0, 'BINH THUONG']]
for ten, t, i, v, du_kien in CA_BIEN:
    if t > 120 or i > 1.5 * I_DM:
        trang_thai = 'SU CO'
    elif t > 95 or i > 1.2 * I_DM or v > 7.1:
        trang_thai = 'CANH BAO'
    elif t > 80 or v > 4.5:
        trang_thai = 'THEO DOI'
    else:
        trang_thai = 'BINH THUONG'
    if trang_thai == du_kien:
        danh_gia = 'DAT'
    else:
        danh_gia = 'HONG'
    print(f'{ten}: du kien {du_kien:<12} thuc te {trang_thai:<12} {danh_gia}')
