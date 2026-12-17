"""Bai 2.4 - So le lon nhat trong ba so nguyen (neu khong co: so nho nhat).

Hai loi giai: liet ke 8 truong hop / loc + max (<= 6 dong).
Chay    : python Chuong2_Bai2.4.py  (chay 5 ca cho ca hai loi giai)
"""


def le_lon_nhat_8_truong_hop(x, y, z):
    """Gia thiet: x, y, z la so nguyen.
       Tra ve: so le lon nhat; neu khong co so le, so nho nhat.
       Cach lam: liet ke 8 to hop chan/le."""
    lx, ly, lz = x % 2 != 0, y % 2 != 0, z % 2 != 0
    if lx and ly and lz:
        return max(x, y, z)
    elif lx and ly and not lz:
        return max(x, y)
    elif lx and not ly and lz:
        return max(x, z)
    elif not lx and ly and lz:
        return max(y, z)
    elif lx and not ly and not lz:
        return x
    elif not lx and ly and not lz:
        return y
    elif not lx and not ly and lz:
        return z
    else:                               # ca ba deu chan
        return min(x, y, z)


def le_lon_nhat_ngan(x, y, z):
    """Nhu tren. Cach lam: loc cac so le roi lay max."""
    cac_so_le = [v for v in (x, y, z) if v % 2 != 0]
    if cac_so_le:
        return max(cac_so_le)
    return min(x, y, z)


if __name__ == '__main__':
    CA = [((3, 5, 7), 7), ((2, 4, 6), 2), ((2, 9, 4), 9), ((-3, -5, -7), -3),
          ((0, 0, 0), 0)]
    for vao, ra in CA:
        print(vao, '->', le_lon_nhat_8_truong_hop(*vao), le_lon_nhat_ngan(*vao),
              '(du kien', ra, ')')
