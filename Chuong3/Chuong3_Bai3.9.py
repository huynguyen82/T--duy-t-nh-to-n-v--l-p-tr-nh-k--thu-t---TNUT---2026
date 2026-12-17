"""Bai 3.9 - Bang so lieu 2 chieu: tb toan bang, tb hang, tb cot, chuyen vi.

Dau vao : danh sach long nhau m x n (cac hang cung do dai).
Dau ra  : tb toan bang, danh sach tb hang, tb cot, bang chuyen vi n x m.
Chay    : python Chuong3_Bai3.9.py
"""


def trung_binh_bang(bang):
    """Gia thiet: bang khac rong, cac hang cung do dai. Tra ve tb toan bang."""
    tong, dem = 0.0, 0
    for hang in bang:
        for v in hang:
            tong += v
            dem += 1
    return tong / dem


def trung_binh_hang(bang):
    """Tra ve danh sach trung binh cua tung hang."""
    ket_qua = []
    for hang in bang:
        ket_qua.append(sum(hang) / len(hang))
    return ket_qua


def trung_binh_cot(bang):
    """Gia thiet: cac hang cung do dai. Tra ve danh sach tb tung cot."""
    so_hang, so_cot = len(bang), len(bang[0])
    ket_qua = []
    for j in range(so_cot):                 # ngoai: cot
        tong = 0.0
        for i in range(so_hang):            # trong: hang
            tong += bang[i][j]
        ket_qua.append(tong / so_hang)
    return ket_qua


def chuyen_vi(bang):
    """Tra ve bang moi T voi T[j][i] = bang[i][j] (khong sua bang goc)."""
    so_hang, so_cot = len(bang), len(bang[0])
    return [[bang[i][j] for i in range(so_hang)] for j in range(so_cot)]


if __name__ == '__main__':
    for bang in ([[78.2, 81.5, 96.4], [72.0, 88.1, 91.3], [79.8, 84.2, 86.0]],
                 [[1.0, 2.0, 3.0, 4.0], [5.0, 6.0, 7.0, 8.0]]):
        print('Bang     :', bang)
        print('tb bang  :', round(trung_binh_bang(bang), 2))
        print('tb hang  :', [round(v, 2) for v in trung_binh_hang(bang)])
        print('tb cot   :', [round(v, 2) for v in trung_binh_cot(bang)])
        print('chuyen vi:', chuyen_vi(bang), '\n')
