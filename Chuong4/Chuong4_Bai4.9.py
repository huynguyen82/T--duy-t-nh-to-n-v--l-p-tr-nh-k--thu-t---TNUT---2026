"""Bai 4.9 - Hai cach to chuc ma (lien mach / nam ham) cho bai giam sat dong co.

Chay    : python Chuong4_Bai4.9.py  (in bao cao cua ca hai phien ban)
"""


# Moi lan do: [T (do C), I (A), V (mm/s)]
DU_LIEU = [[78.2, 45.0, 2.8], [81.5, 48.0, 3.4], [88.0, 52.6, 4.5],
           [93.5, 60.2, 5.6], [95.0, 61.0, 6.0], [97.8, 62.5, 7.2],
           [121.5, 76.0, 7.4]]


def ban_lien_mach(du_lieu):
    dem_bt = 0
    dem_td = 0
    dem_cb = 0
    dem_sc = 0
    t_max = du_lieu[0][0]
    for t, i, v in du_lieu:
        if t > 120 or i > 1.5 * 50:
            tt = 'SU CO'
            dem_sc += 1
        elif t > 95 or i > 1.2 * 50 or v > 7.1:
            tt = 'CANH BAO'
            dem_cb += 1
        elif t > 80 or v > 4.5:
            tt = 'THEO DOI'
            dem_td += 1
        else:
            tt = 'BINH THUONG'
            dem_bt += 1
        if t > t_max:
            t_max = t
        print(f'T={t:6.1f} I={i:5.1f} V={v:4.1f} -> {tt}')
    print(f'BINH THUONG : {dem_bt}')
    print(f'THEO DOI    : {dem_td}')
    print(f'CANH BAO    : {dem_cb}')
    print(f'SU CO       : {dem_sc}')
    print('T lon nhat:', t_max)


I_DM = 50.0
NGUONG_T = [80, 95, 120]              # THEO DOI, CANH BAO, SU CO
NGUONG_V = [4.5, 7.1]                 # THEO DOI, CANH BAO
HE_SO_I = [1.2, 1.5]                  # CANH BAO, SU CO (nhan voi I_DM)
TRANG_THAI = ['BINH THUONG', 'THEO DOI', 'CANH BAO', 'SU CO']


def phan_loai(t, i, v, nguong_t=NGUONG_T, nguong_v=NGUONG_V,
              he_so_i=HE_SO_I, i_dm=I_DM):
    """Tra ve trang thai cua mot lan do theo cac nguong truyen vao."""
    if t > nguong_t[2] or i > he_so_i[1] * i_dm:
        return 'SU CO'
    if t > nguong_t[1] or i > he_so_i[0] * i_dm or v > nguong_v[1]:
        return 'CANH BAO'
    if t > nguong_t[0] or v > nguong_v[0]:
        return 'THEO DOI'
    return 'BINH THUONG'


def dem_trang_thai(cac_trang_thai):
    """Tra ve danh sach 4 so dem, theo thu tu cua TRANG_THAI."""
    dem = [0, 0, 0, 0]
    for tt in cac_trang_thai:
        for k in range(len(TRANG_THAI)):
            if tt == TRANG_THAI[k]:
                dem[k] += 1
    return dem


def gia_tri_lon_nhat(day):
    """Tra ve phan tu lon nhat cua day; None neu day rong."""
    if len(day) == 0:
        return None
    return max(day)


def lap_bao_cao(du_lieu):
    """Tra ve danh sach dong bao cao (khong in)."""
    dong = []
    cac_trang_thai = []
    nhiet_do = []
    for t, i, v in du_lieu:
        tt = phan_loai(t, i, v)
        cac_trang_thai.append(tt)
        nhiet_do.append(t)
        dong.append(f'T={t:6.1f} I={i:5.1f} V={v:4.1f} -> {tt}')
    dem = dem_trang_thai(cac_trang_thai)
    for k in range(len(TRANG_THAI)):
        dong.append(f'{TRANG_THAI[k]:<12}: {dem[k]}')
    dong.append(f'T lon nhat: {gia_tri_lon_nhat(nhiet_do)}')
    return dong


def ban_nam_ham(du_lieu):
    """Hieu ung phu: in bao cao."""
    for d in lap_bao_cao(du_lieu):
        print(d)


dem_ca = [0, 0]                 # [so ca DAT, so ca HONG]


def kiem_tra(mo_ta, thuc_te, mong_doi):
    """In DAT/HONG cho mot ca kiem thu (khuon mau muc 4.6.3)."""
    if thuc_te == mong_doi:
        dem_ca[0] = dem_ca[0] + 1
        print(f'DAT  : {mo_ta}')
    else:
        dem_ca[1] = dem_ca[1] + 1
        print(f'HONG : {mo_ta} -> nhan {thuc_te}, cho doi {mong_doi}')


def tong_ket():
    """In tong so ca dat / hong; tra ve so ca hong."""
    print(f'Tong ket: {dem_ca[0]} dat, {dem_ca[1]} hong.')
    return dem_ca[1]


print('--- Ban lien mach ---')
ban_lien_mach(DU_LIEU)
print('--- Ban nam ham ---')
ban_nam_ham(DU_LIEU)
