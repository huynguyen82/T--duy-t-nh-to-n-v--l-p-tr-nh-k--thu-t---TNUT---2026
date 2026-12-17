"""Bai 5.10 (TL3) - Cau truc du lieu cho bai dai DC-01: danh sach phep do,
tuple (thoi_diem, gia_tri, don_vi), tu dien nguong, tu dien long nhau danh muc
thiet bi; ham thong ke theo nhom.

Kiem thu: Chuong5_Bai5.10_KiemThu.py
Chay    : python Chuong5_Bai5.10.py
"""


NGUONG = {                     # bang tra nguong (muc 3.1.4) - tu dien
    't_theo_doi': 80.0, 't_canh_bao': 95.0, 't_su_co': 120.0,
    'k_canh_bao': 1.2, 'k_su_co': 1.5,          # he so nhan voi I_dm
    'v_theo_doi': 4.5, 'v_canh_bao': 7.1,
}
TRANG_THAI = ('BINH THUONG', 'THEO DOI', 'CANH BAO', 'SU CO')


def _chuoi(ds, don_vi):
    """Tao danh sach phep do (thoi_diem, gia_tri, don_vi) tu cac cap."""
    return [(td, gt, don_vi) for td, gt in ds]


DANH_MUC = {                   # danh muc thiet bi - tu dien long nhau
    'DC-01': {
        'ten': 'Dong co bom nuoc', 'i_dm': 50.0, 'cong_suat_kw': 30.0,
        'so_do': {
            'nhiet_do': _chuoi([('08:00', 78.2), ('08:01', 81.5),
                                ('08:02', 95.0), ('08:03', 97.8),
                                ('08:04', 121.5)], 'C'),
            'dong_dien': _chuoi([('08:00', 45.0), ('08:01', 48.0),
                                 ('08:02', 61.0), ('08:03', 62.5),
                                 ('08:04', 76.0)], 'A'),
            'do_rung': _chuoi([('08:00', 2.8), ('08:01', 3.4),
                               ('08:02', 6.0), ('08:03', 7.2),
                               ('08:04', 7.4)], 'mm/s'),
        },
    },
    'DC-02': {
        'ten': 'Dong co quat gio', 'i_dm': 20.0, 'cong_suat_kw': 11.0,
        'so_do': {
            'nhiet_do': _chuoi([('08:00', 70.0), ('08:01', 82.0)], 'C'),
            'dong_dien': _chuoi([('08:00', 18.0), ('08:01', 25.0)], 'A'),
            'do_rung': _chuoi([('08:00', 2.0), ('08:01', 3.0)], 'mm/s'),
        },
    },
}


def gia_tri(chuoi_do):
    """Tra ve danh sach MOI cac gia tri so cua mot day phep do."""
    return [gt for _, gt, _ in chuoi_do]


def thong_ke(day):
    """Tra ve (min, max, tb) cua day so; None neu rong."""
    if not day:
        return None
    return min(day), max(day), sum(day) / len(day)


def phan_loai(t, i, v, i_dm, nguong=NGUONG):
    """Gia thiet: i_dm > 0; nguong co du 7 khoa cua NGUONG.
       Tra ve trang thai theo quy tac muc 3.1.4 (so sanh ngat)."""
    n = nguong
    if t > n['t_su_co'] or i > n['k_su_co'] * i_dm:
        return 'SU CO'
    if (t > n['t_canh_bao'] or i > n['k_canh_bao'] * i_dm
            or v > n['v_canh_bao']):
        return 'CANH BAO'
    if t > n['t_theo_doi'] or v > n['v_theo_doi']:
        return 'THEO DOI'
    return 'BINH THUONG'


def trang_thai_thiet_bi(thiet_bi):
    """Gia thiet: thiet_bi la mot muc cua DANH_MUC; ba day so do cung do dai
       va cung thoi diem theo thu tu.
       Tra ve: danh sach MOI (thoi_diem, trang_thai). Khong sua thiet_bi."""
    sd = thiet_bi['so_do']
    ket_qua = []
    for (td, t, _), (_, i, _), (_, v, _) in zip(sd['nhiet_do'],
                                                sd['dong_dien'], sd['do_rung']):
        ket_qua.append((td, phan_loai(t, i, v, thiet_bi['i_dm'])))
    return ket_qua


def thong_ke_theo_nhom(danh_muc):
    """Gia thiet: danh_muc co cau truc nhu DANH_MUC.
       Tra ve: dict {ma: {'so_lan_do': n, 'dem': {trang_thai: so_lan},
                          'nhiet_do': (min, max, tb) hoac None}}.
       Hieu ung phu: khong co (khong sua danh_muc)."""
    ket_qua = {}
    for ma, tb in danh_muc.items():
        dem = {tt: 0 for tt in TRANG_THAI}
        cac_tt = trang_thai_thiet_bi(tb)
        for _, tt in cac_tt:
            dem[tt] += 1
        ket_qua[ma] = {'so_lan_do': len(cac_tt), 'dem': dem,
                       'nhiet_do': thong_ke(gia_tri(tb['so_do']['nhiet_do']))}
    return ket_qua


if __name__ == '__main__':
    for ma, kq in thong_ke_theo_nhom(DANH_MUC).items():
        print(ma, kq)
