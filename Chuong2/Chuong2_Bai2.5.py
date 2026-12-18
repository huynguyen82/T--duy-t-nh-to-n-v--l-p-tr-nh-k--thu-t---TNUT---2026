"""Bai 2.5 - Doi so nguyen duong sang nhi phan bang chia lien tiep cho 2.

Dau vao : so nguyen duong n - nhap tu ban phim.
Dau ra  : chuoi '0'/'1' va doi chieu voi bin(n)[2:].
Chay    : python Chuong2_Bai2.5.py
"""


n = int(input('So nguyen duong n: '))
n_ban_dau = n
ket_qua = ''
while n > 0:                          # while: muc 3.2 (so lan chia chua biet truoc)
    ket_qua = str(n % 2) + ket_qua    # chu so moi dat TRUOC cac chu so cu
    n = n // 2
print(n_ban_dau, '->', ket_qua)
print('Doi chieu bin(n)[2:]:', bin(n_ban_dau)[2:])
