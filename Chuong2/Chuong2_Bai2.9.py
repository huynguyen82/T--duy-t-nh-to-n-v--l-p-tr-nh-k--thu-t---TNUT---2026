"""Bai 2.9 - Bang cong suat P = U*I*cos(phi), I = 1..10 A, cos = 0.80/0.85/0.90.

Dau vao : U (V, > 0).
Dau ra  : bang 10 dong, 4 cot thang hang, dau phan cach hang nghin.
Chay    : python Chuong2_Bai2.9.py  (Enter de dung U = 220)
"""


CAC_COS_PHI = (0.80, 0.85, 0.90)


def bang_cong_suat(u, cac_cos_phi=CAC_COS_PHI, i_max=10):
    """Gia thiet: u > 0 (V).
       Tra ve: danh sach chuoi - dong tieu de, dong ke, va i_max dong
               du lieu (I tu 1 den i_max A), cong suat tinh bang W.
       Hieu ung phu: khong co."""
    dong = [f"{'I (A)':>6}" + ''.join(f'{f"cos={c:.2f} (W)":>16}'
                                      for c in cac_cos_phi),
            '-' * (6 + 16 * len(cac_cos_phi))]
    for i in range(1, i_max + 1):
        dong.append(f'{i:>6}' + ''.join(f'{u * i * c:>16,.2f}'
                                        for c in cac_cos_phi))
    return dong


def hoi(loi_nhac):
    """Doc mot dong tu ban phim; tra ve '' neu khong con du lieu vao."""
    try:
        return input(loi_nhac).strip()
    except EOFError:
        return ''


if __name__ == '__main__':
    s = hoi('Dien ap U (V) [220]: ')
    print('\n'.join(bang_cong_suat(float(s) if s else 220)))
