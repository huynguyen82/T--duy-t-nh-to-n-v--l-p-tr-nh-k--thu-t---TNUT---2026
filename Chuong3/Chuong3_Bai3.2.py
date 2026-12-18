"""Bai 3.2 - Tong cac so nguyen to 2 < x < 1000 (= 76125); dem so phep chia.

Hai phien ban: thu moi uoc 2..x-1 / chi thu uoc le toi can bac hai.
Chay    : python Chuong3_Bai3.2.py
"""


den = 1000

# Phien ban 1: thu moi uoc 2..x-1
tong = 0
so_phep_chia = 0
for x in range(3, den):
    la_nguyen_to = True
    for uoc in range(2, x):               # thu moi uoc tu 2 den x - 1
        so_phep_chia += 1
        if x % uoc == 0:
            la_nguyen_to = False
            break                         # da co uoc: khong can thu tiep
    if la_nguyen_to:
        tong += x
print('Phien ban 1: tong =', tong, '| so phep chia =', so_phep_chia)

# Phien ban 2: chi thu uoc le toi can bac hai
tong = 0
so_phep_chia = 0
for x in range(3, den):
    so_phep_chia += 1
    if x % 2 == 0:                        # so chan > 2: khong nguyen to
        la_nguyen_to = False
    else:
        la_nguyen_to = True
        uoc = 3
        while uoc * uoc <= x:             # chi thu uoc le toi can bac hai
            so_phep_chia += 1
            if x % uoc == 0:
                la_nguyen_to = False
                break
            uoc += 2
    if la_nguyen_to:
        tong += x
print('Phien ban 2: tong =', tong, '| so phep chia =', so_phep_chia)
