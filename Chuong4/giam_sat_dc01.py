"""giam_sat_dc01 - cac ham tinh toan cho giam sat dong co DC-01 (bai 4.10).

Khong ham nao goi print hay input: moi ham deu kiem thu tu dong duoc.
"""

I_DM = 50.0                                   # A
T_MIN = -40.0                                 # do C, pham vi do cam bien
T_MAX = 200.0
TRANG_THAI = ['BINH THUONG', 'THEO DOI', 'CANH BAO', 'SU CO']


def kiem_tra_lan_do(t, i, v):
    """Gia thiet: t, i, v la so thuc.
       Tra ve: '' (chuoi rong) neu lan do hop le; nguoc lai ly do dau tien:
               'nhiet do ngoai pham vi' (t ngoai [-40; 200]),
               'dong dien am' (i < 0), 'do rung am' (v < 0).
       Hieu ung phu: khong co."""
    if t < T_MIN or t > T_MAX:
        return 'nhiet do ngoai pham vi'
    if i < 0:
        return 'dong dien am'
    if v < 0:
        return 'do rung am'
    return ''


def phan_loai(t, i, v, i_dm=I_DM):
    """Gia thiet: lan do hop le; i_dm > 0.
       Tra ve: 'SU CO' / 'CANH BAO' / 'THEO DOI' / 'BINH THUONG' theo quy tac
               muc 3.1.4 (so sanh ngat: bang nguong khong vuot).
       Hieu ung phu: khong co."""
    if t > 120 or i > 1.5 * i_dm:
        return 'SU CO'
    if t > 95 or i > 1.2 * i_dm or v > 7.1:
        return 'CANH BAO'
    if t > 80 or v > 4.5:
        return 'THEO DOI'
    return 'BINH THUONG'


def thong_ke(day):
    """Gia thiet: day la danh sach so.
       Tra ve: danh sach [nho_nhat, lon_nhat, trung_binh]; [] neu day rong.
       Hieu ung phu: khong co."""
    if len(day) == 0:
        return []
    return [min(day), max(day), sum(day) / len(day)]


def dem_trang_thai(cac_lan_do, i_dm=I_DM):
    """Gia thiet: cac_lan_do la danh sach [thoi_diem, t, i, v].
       Tra ve: danh sach 4 so dem theo thu tu TRANG_THAI; lan do khong hop
               le bi bo qua (khong dem).
       Hieu ung phu: khong co (khong sua cac_lan_do)."""
    dem = [0, 0, 0, 0]
    for thoi_diem, t, i, v in cac_lan_do:
        if kiem_tra_lan_do(t, i, v) == '':
            tt = phan_loai(t, i, v, i_dm)
            for k in range(len(TRANG_THAI)):
                if tt == TRANG_THAI[k]:
                    dem[k] += 1
    return dem


def lap_bao_cao(cac_lan_do, i_dm=I_DM):
    """Tra ve: danh sach dong bao cao: tung lan do (trang thai hoac ly do
       loai), so lan moi trang thai, thong ke nhiet do cac lan hop le.
       Hieu ung phu: khong co."""
    dong = []
    nhiet_do = []
    for thoi_diem, t, i, v in cac_lan_do:
        ly_do = kiem_tra_lan_do(t, i, v)
        if ly_do != '':
            dong.append(f'{thoi_diem}  LOAI: {ly_do}')
        else:
            nhiet_do.append(t)
            dong.append(f'{thoi_diem}  T={t:6.1f} I={i:5.1f} V={v:4.1f}'
                        f' -> {phan_loai(t, i, v, i_dm)}')
    dem = dem_trang_thai(cac_lan_do, i_dm)
    for k in range(len(TRANG_THAI)):
        dong.append(f'{TRANG_THAI[k]:<12}: {dem[k]:>2} lan')
    tk = thong_ke(nhiet_do)
    if len(tk) == 0:
        dong.append('Khong co lan do hop le')
    else:
        dong.append(f'Nhiet do: min {tk[0]:.1f}, max {tk[1]:.1f},'
                    f' tb {tk[2]:.2f} do C')
    return dong


# Moi lan do: [thoi diem, T (do C), I (A), V (mm/s)]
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
    ['08:20', -55.0, 47.0, 3.0],              # loi cam bien nhiet
    ['08:21', 85.0, 48.0, -1.0],              # loi cam bien rung
]
