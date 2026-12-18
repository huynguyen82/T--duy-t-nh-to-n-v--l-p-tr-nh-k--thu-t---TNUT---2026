"""Bai 6.7 - Chuong trinh thong ke va phan loai so do DA SUA nam loi
(ban goc: san_loi_ban_goc.py; kiem thu: Chuong6_Bai6.7_KiemThu.py).

Chay    : python Chuong6_Bai6.7.py   (Enter de dung tep mau)
"""


NGUONG = 85.0


def doc_du_lieu(ten_tep, nhat_ky=None):
    """Gia thiet: ten_tep la tep van ban UTF-8, moi dong mot so.
       Tra ve: danh sach so thuc doc duoc; dong trong bi bo qua; dong khong
               doi duoc sang so bi bo qua va, neu nhat_ky la danh sach, ghi
               (so_dong, noi_dung) vao nhat_ky.
       Gay ra FileNotFoundError neu tep khong ton tai."""
    du_lieu = []
    with open(ten_tep, encoding='utf-8') as f:                 # loi 1
        for so_dong, dong in enumerate(f, start=1):
            dong = dong.strip()
            if dong == '':
                continue
            try:
                du_lieu.append(float(dong.replace(',', '.')))
            except ValueError:
                if nhat_ky is not None:
                    nhat_ky.append((so_dong, dong))
    return du_lieu


def thong_ke(du_lieu):
    """Tra ve (trung_binh, lon_nhat); (None, None) neu du_lieu rong."""
    if len(du_lieu) == 0:                                       # loi 4
        return None, None
    tong = 0
    lon_nhat = du_lieu[0]                                       # loi 3
    for v in du_lieu:                                           # loi 2
        tong = tong + v
        if v > lon_nhat:
            lon_nhat = v
    return tong / len(du_lieu), lon_nhat


def phan_loai(gia_tri):
    """Tra ve 'VUOT' / 'DUNG NGUONG' / 'OK' so voi NGUONG."""
    if gia_tri > NGUONG:
        return 'VUOT'
    elif gia_tri == NGUONG:
        return 'DUNG NGUONG'
    else:
        return 'OK'


def chay(ten_tep):
    """Hieu ung phu: in trung binh, lon nhat va so gia tri khong vuot nguong.
       Tra ve: so gia tri khong vuot nguong."""
    du_lieu = doc_du_lieu(ten_tep)
    tb, max_ = thong_ke(du_lieu)
    print('Trung binh:', tb)
    print('Lon nhat:', max_)
    con_lai = [v for v in du_lieu if phan_loai(v) != 'VUOT']   # loi 5
    print('Con lai:', len(con_lai))
    return len(con_lai)


if __name__ == '__main__':
    print(thong_ke([10.0, 1.0, 1.0]), thong_ke([-4.0, -9.0]), thong_ke([]))
    ten_tep = input('Tep so lieu (Enter = du_lieu/so_lieu_6_7.txt): ').strip()
    if ten_tep == '':
        ten_tep = 'du_lieu/so_lieu_6_7.txt'
    chay(ten_tep)
