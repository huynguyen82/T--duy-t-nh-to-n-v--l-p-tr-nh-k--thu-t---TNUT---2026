"""Bai 4.10 (TH3) - Chuong trinh giam sat dong co DC-01 tach thanh 5 ham.

Ham     : nam trong module giam_sat_dc01.py (cung thu muc): kiem_tra_lan_do,
          phan_loai, thong_ke, dem_trang_thai, lap_bao_cao.
Kiem thu: Chuong4_Bai4.10_KiemThu.py
Chay    : python Chuong4_Bai4.10.py
"""


from giam_sat_dc01 import lap_bao_cao, DU_LIEU_DO


if __name__ == '__main__':
    for dong in lap_bao_cao(DU_LIEU_DO):
        print(dong)
