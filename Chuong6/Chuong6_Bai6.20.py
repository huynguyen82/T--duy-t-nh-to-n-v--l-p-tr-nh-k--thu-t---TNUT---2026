"""Bai 6.20 (TL5-TH5) - Chuc nang canh bao xu huong: 3 gia tri lien tiep tang
ngat va gia tri cuoi > 90 % nguong. Kich ban kiem thu viet truoc; ma nhan duoc
(MINH HOA) va ma da sua.

Chay    : python Chuong6_Bai6.20.py
"""


CA_620 = [
    # [mo ta, day, nguong, mong doi]
    ['rong', [], 95, []],
    ['BIEN 2 phan tu', [80, 90], 95, []],
    ['thong thuong: 3 tang, cuoi 90 > 85.5', [80, 85, 90], 95, [2]],
    ['BIEN cuoi dung bang 90 %', [70, 80, 90], 100, []],
    ['BIEN cuoi ngay tren 90 %', [70, 80, 90.1], 100, [2]],
    ['BIEN hai gia tri bang nhau khong la tang', [80, 86, 86, 90], 95, []],
    ['4 gia tri tang -> 2 canh bao chong nhau', [80, 86, 88, 92], 95, [2, 3]],
    ['tang nhung duoi 90 %', [60, 70, 80], 100, []],
    ['giam', [99, 98, 97], 100, []],
    ['tang-giam-tang', [86, 87, 88, 80, 90, 91, 92], 95, [2, 5, 6]],
]


def chay_kich_ban(ham):
    """Tra ve so ca hong; kiem tra ca viec khong sua day."""
    hong = 0
    for mo_ta, day, nguong, mong_doi in CA_620:
        goc = day.copy()
        try:
            kq = ham(day, nguong)
        except Exception as e:
            kq = type(e).__name__
        if kq == mong_doi and day == goc:
            print(f'  DAT  | {mo_ta}: nhan {kq}')
        else:
            hong += 1
            print(f'  HONG | {mo_ta}: nhan {kq}, cho doi {mong_doi}')
    print(f'  => {hong} ca hong / {len(CA_620)}')
    return hong


def canh_bao_xu_huong(day, nguong, ti_le=0.9):
    """Gia thiet: day la danh sach so theo thu tu thoi gian; nguong > 0.
       Tra ve: danh sach chi so i (2 <= i < len(day)) sao cho
               day[i-2] < day[i-1] < day[i] va day[i] > ti_le * nguong.
               Day co it hon 3 phan tu -> [].
       Hieu ung phu: khong co."""
    nguong_xu_huong = ti_le * nguong
    ket_qua = []
    for i in range(2, len(day)):
        if day[i - 2] < day[i - 1] < day[i] and day[i] > nguong_xu_huong:
            ket_qua.append(i)
    return ket_qua


def bao_cao_xu_huong(thoi_diem, day, nguong, ten='nhiet_do', don_vi='do C'):
    """Tra ve danh sach dong canh bao xu huong (khong in)."""
    cac_dong = []
    for i in canh_bao_xu_huong(day, nguong):
        cac_dong.append(f'{thoi_diem[i]}: {ten} tang 3 lan lien tiep '
                        f'({day[i-2]} -> {day[i-1]} -> {day[i]} {don_vi}), '
                        f'gia tri cuoi = {100 * day[i] / nguong:.0f} % nguong '
                        f'{nguong} {don_vi}')
    return cac_dong


# ----- Ma nhan duoc (nguyen van)
def canh_bao_xu_huong(day, nguong, ti_le=0.9):
    ket_qua = []
    for i in range(len(day) - 2):
        if day[i] < day[i + 1] < day[i + 2] and day[i + 2] >= ti_le * nguong:
            ket_qua.append(i)
    return ket_qua


ham_ai = canh_bao_xu_huong   # giu lai truoc khi dinh nghia ban da sua


if __name__ == '__main__':
    print('Ma nhan duoc:')
    chay_kich_ban(ham_ai)
    print('Ma da sua:')
    chay_kich_ban(canh_bao_xu_huong)
