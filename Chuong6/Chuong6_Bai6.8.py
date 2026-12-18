"""Bai 6.8 - Doc vet ngan xep cua ba chuong trinh du_lieu/vet_*.py (KeyError,
TypeError, RecursionError); chi ra noi xay ra / noi bat nguon; ban da sua.

Chay    : python du_lieu/vet_1_keyerror.py   (xem vet loi; tuong tu vet_2, vet_3)
          python Chuong6_Bai6.8.py              (cac ham da sua)
"""


NGUONG = {'DC-01': 95.0, 'DC-02': 80.0}


def chuan_hoa_ma(ma_tho):
    """Doi ma go tat ('dc1', 'DC-2') thanh ma chuan ('DC-01', 'DC-02')."""
    so = int(ma_tho.upper().replace('DC', '').replace('-', ''))
    return f'DC-{so:02d}'


def tra_nguong(ma):
    return NGUONG[ma]


def doc_so_lieu(dong):
    """Tach mot dong '78.2;81.5;96.4' thanh danh sach SO THUC."""
    return [float(x) for x in dong.split(';')]


def trung_binh(ds):
    return sum(ds) / len(ds)


def so_cach_xep(n):
    """Gia thiet: n la so nguyen khong am. Tra ve n!"""
    if type(n) != int or n < 0:
        raise ValueError(f'n phai la so nguyen khong am, nhan {n}')
    if n == 0:
        return 1
    return n * so_cach_xep(n - 1)


if __name__ == '__main__':
    print('Vet 1:', 97.0 > tra_nguong(chuan_hoa_ma('dc1')), chuan_hoa_ma('DC-2'))
    print('Vet 2:', round(trung_binh(doc_so_lieu('78.2;81.5;96.4')), 2))
    print('Vet 3:', so_cach_xep(10 // 4))
    try:
        so_cach_xep(10 / 4)
    except ValueError as e:
        print('Vet 3, goi sai: bao loi ngay lan goi dau:', e)
