"""Bai 3.6 - Tien cong leo bo Empire State: tong 1 + 2 + 4 + ... (n tang).

Dau vao : so tang n.
Dau ra  : tong tien cong (xu) va (do la); n = 102 -> 2**102 - 1 xu.
Chay    : python Chuong3_Bai3.6.py
"""


def tien_cong(so_tang):
    """Gia thiet: so_tang nguyen >= 0.
       Tra ve: tong tien cong tinh bang xu (so nguyen).
       Hieu ung phu: khong co."""
    tong = 0
    tien_tang = 1                  # tang 1 duoc 1 xu
    for _ in range(so_tang):
        tong += tien_tang
        tien_tang *= 2             # tang ke tiep gap doi
    return tong


def doi_ra_do_la(xu):
    """Tra ve chuoi so do la (100 xu = 1 do la), tinh dung tren so nguyen."""
    return f'{xu // 100:,}.{xu % 100:02d}'


if __name__ == '__main__':
    for n in (1, 10, 102):
        xu = tien_cong(n)
        print(f'n = {n}: {xu:,} xu = {doi_ra_do_la(xu)} USD')
