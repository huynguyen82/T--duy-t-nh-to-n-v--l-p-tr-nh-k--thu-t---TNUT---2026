"""Bai 5.1 - append, insert, remove, sort tren danh sach diem; loi diem = diem.sort().

Chay    : python Chuong5_Bai5.1.py
"""


def thao_tac():
    """Thuc hien 5 buoc cua de; tra ve danh sach (ten_buoc, ban_sao_diem)."""
    nhat_ky = []
    diem = [9.5, 8.0, 7.0, 10.0]
    nhat_ky.append(('tao', list(diem)))
    diem.append(6.5)
    nhat_ky.append(('append(6.5)', list(diem)))
    diem.insert(0, 5.0)
    nhat_ky.append(('insert(0, 5.0)', list(diem)))
    diem.remove(7.0)
    nhat_ky.append(('remove(7.0)', list(diem)))
    diem.sort()
    nhat_ky.append(('sort()', list(diem)))
    return nhat_ky


if __name__ == '__main__':
    for buoc, ds in thao_tac():
        print(f'{buoc:<15} -> {ds}')
    diem = [9.5, 8.0, 7.0, 10.0]
    diem = diem.sort()
    print('Sau diem = diem.sort():', diem)
