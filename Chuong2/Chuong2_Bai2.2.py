"""Bai 2.2 - Doi so giay thanh dang h:mm:ss bang // va %.

Dau vao : giay (so nguyen khong am).
Dau ra  : chuoi h:mm:ss.
Chay    : python Chuong2_Bai2.2.py
"""


def doi_gio_phut_giay(giay):
    """Gia thiet: giay la so nguyen khong am.
       Tra ve: chuoi dang h:mm:ss (phut, giay luon hai chu so).
       Hieu ung phu: khong co."""
    gio = giay // 3600
    phut = giay % 3600 // 60
    giay_le = giay % 60
    return f'{gio}:{phut:02d}:{giay_le:02d}'


def hoi(loi_nhac):
    """Doc mot dong tu ban phim; tra ve '' neu khong con du lieu vao."""
    try:
        return input(loi_nhac).strip()
    except EOFError:
        return ''


if __name__ == '__main__':
    for g in (0, 59, 60, 3661, 86399):
        print(g, '->', doi_gio_phut_giay(g))
    while True:
        s = hoi('\nSo giay (Enter de thoat): ')
        if s == '':
            break
        print(doi_gio_phut_giay(int(s)))
