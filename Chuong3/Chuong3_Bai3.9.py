"""Bai 3.9 - Bang so lieu 2 chieu: tb toan bang, tb hang, tb cot, chuyen vi.

Dau vao : danh sach long nhau m x n (cac hang cung do dai), cho san.
Dau ra  : tb toan bang, danh sach tb hang, tb cot, bang chuyen vi n x m.
Chay    : python Chuong3_Bai3.9.py
"""


CAC_BANG = [[[78.2, 81.5, 96.4], [72.0, 88.1, 91.3], [79.8, 84.2, 86.0]],
            [[1.0, 2.0, 3.0, 4.0], [5.0, 6.0, 7.0, 8.0]]]
for bang in CAC_BANG:
    print('Bang        :', bang)
    so_hang = len(bang)
    so_cot = len(bang[0])             # gia thiet: moi hang cung do dai

    # Trung binh toan bang: duyet moi phan tu
    tong = 0.0
    for hang in bang:
        for v in hang:
            tong += v
    tb_bang = tong / (so_hang * so_cot)

    # Trung binh tung hang: vong ngoai theo hang, vong trong theo cot
    tb_hang = []
    for hang in bang:
        tong = 0.0
        for v in hang:
            tong += v
        tb_hang.append(round(tong / so_cot, 2))

    # Trung binh tung cot: vong NGOAI theo cot, vong TRONG theo hang
    tb_cot = []
    for j in range(so_cot):
        tong = 0.0
        for i in range(so_hang):
            tong += bang[i][j]
        tb_cot.append(round(tong / so_hang, 2))

    # Chuyen vi: T co so_cot hang, so_hang cot; T[j][i] = bang[i][j]
    T = []
    for j in range(so_cot):
        hang_moi = []
        for i in range(so_hang):
            hang_moi.append(bang[i][j])
        T.append(hang_moi)
    print('tb toan bang:', round(tb_bang, 2))
    print('tb hang     :', tb_hang)
    print('tb cot      :', tb_cot)
    print('chuyen vi   :', T)
    print()
