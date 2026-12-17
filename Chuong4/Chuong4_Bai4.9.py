"""Bai 4.9 - Hai cach to chuc ma (lien mach / nam ham) cho bai giam sat dong co;
do so dong, kha nang kiem thu, so cho sua khi doi nguong.

Chay    : python Chuong4_Bai4.9.py  (in bao cao cua ca hai phien ban)
"""


DU_LIEU = [(78.2, 45.0, 2.8), (81.5, 48.0, 3.4), (88.0, 52.6, 4.5),
           (93.5, 60.2, 5.6), (95.0, 61.0, 6.0), (97.8, 62.5, 7.2),
           (121.5, 76.0, 7.4)]


def ban_lien_mach(du_lieu):
    dem = {'BINH THUONG': 0, 'THEO DOI': 0, 'CANH BAO': 0, 'SU CO': 0}
    t_max = None
    for t, i, v in du_lieu:
        if t > 120 or i > 1.5 * 50:
            tt = 'SU CO'
        elif t > 95 or i > 1.2 * 50 or v > 7.1:
            tt = 'CANH BAO'
        elif t > 80 or v > 4.5:
            tt = 'THEO DOI'
        else:
            tt = 'BINH THUONG'
        dem[tt] += 1
        if t_max is None or t > t_max:
            t_max = t
        print(f'T={t:6.1f} I={i:5.1f} V={v:4.1f} -> {tt}')
    for tt in dem:
        print(f'{tt:<12}: {dem[tt]}')
    print('T lon nhat:', t_max)


CAU_HINH = {'i_dm': 50.0, 't': (80, 95, 120), 'v': (4.5, 7.1),
            'he_so_i': (1.2, 1.5)}
TRANG_THAI = ('BINH THUONG', 'THEO DOI', 'CANH BAO', 'SU CO')


def phan_loai(t, i, v, ch=CAU_HINH):
    """Tra ve trang thai cua mot lan do theo nguong trong cau hinh ch."""
    t1, t2, t3 = ch['t']
    v1, v2 = ch['v']
    k1, k2 = ch['he_so_i']
    if t > t3 or i > k2 * ch['i_dm']:
        return 'SU CO'
    if t > t2 or i > k1 * ch['i_dm'] or v > v2:
        return 'CANH BAO'
    if t > t1 or v > v1:
        return 'THEO DOI'
    return 'BINH THUONG'


def dem_trang_thai(cac_trang_thai):
    """Tra ve dict so lan moi trang thai (du 4 khoa)."""
    dem = {tt: 0 for tt in TRANG_THAI}
    for tt in cac_trang_thai:
        dem[tt] += 1
    return dem


def gia_tri_lon_nhat(day):
    """Tra ve phan tu lon nhat, None neu day rong."""
    return max(day) if day else None


def lap_bao_cao(du_lieu, ch=CAU_HINH):
    """Tra ve danh sach dong bao cao (khong in)."""
    tts = [phan_loai(t, i, v, ch) for t, i, v in du_lieu]
    dong = [f'T={t:6.1f} I={i:5.1f} V={v:4.1f} -> {tt}'
            for (t, i, v), tt in zip(du_lieu, tts)]
    dong += [f'{tt:<12}: {n}' for tt, n in dem_trang_thai(tts).items()]
    dong.append(f'T lon nhat: {gia_tri_lon_nhat([t for t, _, _ in du_lieu])}')
    return dong


def ban_nam_ham(du_lieu):
    """Hieu ung phu: in bao cao."""
    print('\n'.join(lap_bao_cao(du_lieu)))


if __name__ == '__main__':
    print('--- Ban lien mach ---')
    ban_lien_mach(DU_LIEU)
    print('--- Ban nam ham ---')
    ban_nam_ham(DU_LIEU)
