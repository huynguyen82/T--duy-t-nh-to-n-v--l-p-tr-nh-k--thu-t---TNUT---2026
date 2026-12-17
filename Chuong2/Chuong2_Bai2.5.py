"""Bai 2.5 - Doi so nguyen duong sang nhi phan bang chia lien tiep cho 2.

Dau vao : so nguyen duong n.
Dau ra  : chuoi '0'/'1' (trung voi bin(n)[2:]).
Chay    : python Chuong2_Bai2.5.py
"""


def sang_nhi_phan(n):
    """Gia thiet: n la so nguyen duong.
       Tra ve: chuoi cac ky tu '0', '1' la bieu dien nhi phan cua n.
       Hieu ung phu: khong co."""
    ket_qua = ''
    while n > 0:
        ket_qua = str(n % 2) + ket_qua   # chu so moi dung TRUOC
        n = n // 2
    return ket_qua


if __name__ == '__main__':
    for n in (19, 1, 256, 255):
        print(n, '->', sang_nhi_phan(n), '| bin:', bin(n)[2:])
