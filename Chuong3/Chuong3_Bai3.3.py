"""Bai 3.3 - So le lon nhat trong 10 so nguyen nhap vao.

Dau vao : 10 so nguyen (go cach nhau boi khoang trang, co the nhieu dong).
Dau ra  : so le lon nhat hoac 'Khong co so le'.
Chay    : python Chuong3_Bai3.3.py
"""


def le_lon_nhat(cac_so):
    """Gia thiet: cac_so la day (kha duyet) cac so nguyen.
       Tra ve: so le lon nhat, hoac None neu khong co so le nao.
       Hieu ung phu: khong co."""
    lon_nhat = None
    for x in cac_so:
        if x % 2 != 0 and (lon_nhat is None or x > lon_nhat):
            lon_nhat = x
    return lon_nhat


def hoi(loi_nhac):
    """Doc mot dong tu ban phim; tra ve '' neu khong con du lieu vao."""
    try:
        return input(loi_nhac).strip()
    except EOFError:
        return ''


if __name__ == '__main__':
    for du_lieu in ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [2, 4, 6, 8],
                    [-1, -3, -5, -2]):
        print(du_lieu, '->', le_lon_nhat(du_lieu))
    cac_so = []
    while len(cac_so) < 10:
        s = hoi(f'Nhap so (con {10 - len(cac_so)} so, Enter de thoat): ')
        if s == '':
            break
        cac_so += [int(t) for t in s.split()]
    if len(cac_so) >= 10:
        kq = le_lon_nhat(cac_so[:10])
        print('Khong co so le' if kq is None else f'So le lon nhat: {kq}')
