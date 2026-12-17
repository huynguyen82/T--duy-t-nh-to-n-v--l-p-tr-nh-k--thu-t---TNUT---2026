"""Bai 3.7 - Thong ke so lieu do nhap tu ban phim (ket thuc bang dong trong).

Dau vao : nguong, sau do day so thuc (moi so mot dong).
Dau ra  : so mau, min, max, trung binh, so lan vuot nguong (> nguong).
Chay    : python Chuong3_Bai3.7.py
"""


def thong_ke(du_lieu, nguong):
    """Gia thiet: du_lieu la day so thuc; nguong la so thuc.
       Tra ve: dict {so_mau, min, max, tb, vuot} hoac None neu day rong.
               'vuot' dem cac gia tri > nguong (bang nguong khong tinh).
       Hieu ung phu: khong co."""
    so_mau, tong, vuot = 0, 0.0, 0
    nho_nhat = lon_nhat = None
    for v in du_lieu:
        so_mau += 1
        tong += v
        if nho_nhat is None or v < nho_nhat:
            nho_nhat = v
        if lon_nhat is None or v > lon_nhat:
            lon_nhat = v
        if v > nguong:
            vuot += 1
    if so_mau == 0:
        return None
    return {'so_mau': so_mau, 'min': nho_nhat, 'max': lon_nhat,
            'tb': tong / so_mau, 'vuot': vuot}


def mo_ta(kq):
    """Tra ve chuoi ket qua theo dinh dang cua de bai."""
    if kq is None:
        return 'Khong co du lieu'
    return (f"{kq['so_mau']} mau; min {kq['min']:.2f}; max {kq['max']:.2f};"
            f" tb {kq['tb']:.2f}; vuot {kq['vuot']} lan")


def hoi(loi_nhac):
    """Doc mot dong tu ban phim; tra ve '' neu khong con du lieu vao."""
    try:
        return input(loi_nhac).strip()
    except EOFError:
        return ''


if __name__ == '__main__':
    print('Vi du:', mo_ta(thong_ke([78.2, 81.5, 96.4, 72.0, 88.1], 85)))
    s = hoi('Nguong (Enter de thoat): ')
    if s != '':
        nguong = float(s)
        du_lieu = []
        while True:
            dong = hoi('Gia tri (dong trong de ket thuc): ')
            if dong == '':
                break
            du_lieu.append(float(dong))
        print(mo_ta(thong_ke(du_lieu, nguong)))
