"""Giam sat dong co DC-01 (bai 6.10): doc, lam sach, thong ke, ghi ket qua."""
import csv

I_DM = 50.0
TRUONG_SO = ['nhiet_do', 'dong_dien', 'do_rung']
PHAM_VI = {'nhiet_do': [-40.0, 200.0], 'dong_dien': [0.0, 500.0],
           'do_rung': [0.0, 50.0]}
TRANG_THAI = ['BINH THUONG', 'THEO DOI', 'CANH BAO', 'SU CO']


# ------------------------------------------------------------ doc va kiem tra
def chuyen_so(txt):
    """Tra ve so thuc tu chuoi (chap nhan dau phay thap phan); None neu chuoi
       rong hoac khong doi duoc. Khong bao gio gay ngoai le voi chuoi."""
    txt = txt.strip().replace(',', '.')
    if txt == '':
        return None
    try:
        return float(txt)
    except ValueError:
        return None


def phan_tich_dong(dong):
    """Tra ve (ban_ghi, None) neu hop le hoac (None, ly_do).
       ban_ghi: dict thoi_diem, nhiet_do, dong_dien, do_rung."""
    truong = dong.split(';')
    if len(truong) < 1 + len(TRUONG_SO):
        return None, 'thieu truong'
    ban_ghi = {'thoi_diem': truong[0].strip()}
    for ten, txt in zip(TRUONG_SO, truong[1:]):
        gia_tri = chuyen_so(txt)
        if gia_tri is None:
            if txt.strip() == '':
                return None, 'o trong: ' + ten
            return None, 'khong phai so: ' + ten
        thap, cao = PHAM_VI[ten]
        if not thap <= gia_tri <= cao:
            return None, f'ngoai pham vi: {ten}'
        ban_ghi[ten] = gia_tri
    return ban_ghi, None


def doc_so_lieu(ten_tep):
    """Tra ve (du_lieu, nhat_ky). Dong hong KHONG lam dung chuong trinh.
       Gay ra FileNotFoundError neu tep khong ton tai,
                UnicodeDecodeError neu tep khong phai van ban UTF-8."""
    du_lieu = []
    nhat_ky = []
    da_gap = set()
    qua_tieu_de = False
    with open(ten_tep, encoding='utf-8') as f:
        for so_dong, dong in enumerate(f, start=1):
            dong = dong.strip()
            if dong == '' or dong.startswith('#'):
                continue
            if not qua_tieu_de:
                qua_tieu_de = True
                continue
            ban_ghi, ly_do = phan_tich_dong(dong)
            if ban_ghi is None:
                nhat_ky.append((so_dong, dong, ly_do))
            elif ban_ghi['thoi_diem'] in da_gap:
                nhat_ky.append((so_dong, dong, 'trung thoi diem'))
            else:
                da_gap.add(ban_ghi['thoi_diem'])
                du_lieu.append(ban_ghi)
    return du_lieu, nhat_ky


# ------------------------------------------------------------ tinh toan
def phan_loai(t, i, v, i_dm=I_DM):
    """Gia thiet: t, i, v la so; i_dm > 0. Tra ve trang thai (muc 3.1.4)."""
    assert i_dm > 0, f'phan_loai: i_dm phai duong, nhan {i_dm}'
    for x in [t, i, v]:
        assert type(x) == int or type(x) == float, f'phan_loai: {x} khong phai so'
    if t > 120 or i > 1.5 * i_dm:
        return 'SU CO'
    if t > 95 or i > 1.2 * i_dm or v > 7.1:
        return 'CANH BAO'
    if t > 80 or v > 4.5:
        return 'THEO DOI'
    return 'BINH THUONG'


def thong_ke(day):
    """Gia thiet: day la danh sach so KHONG rong.
       Tra ve dict nho_nhat, lon_nhat, trung_binh."""
    assert len(day) > 0, 'thong_ke: day khong duoc rong'
    return {'nho_nhat': min(day), 'lon_nhat': max(day),
            'trung_binh': sum(day) / len(day)}


def dem_trang_thai(du_lieu, i_dm=I_DM):
    """Gia thiet: du_lieu la danh sach ban ghi hop le (co the rong).
       Tra ve dict du 4 trang thai."""
    dem = {'BINH THUONG': 0, 'THEO DOI': 0, 'CANH BAO': 0, 'SU CO': 0}
    for bg in du_lieu:
        dem[phan_loai(bg['nhiet_do'], bg['dong_dien'], bg['do_rung'], i_dm)] += 1
    return dem


def ti_le_loai(so_hop_le, so_loai):
    """Gia thiet: so_hop_le, so_loai la so nguyen >= 0.
       Tra ve phan tram dong bi loai; 0.0 neu khong co dong nao."""
    assert so_hop_le >= 0 and so_loai >= 0, 'ti_le_loai: so dong khong am'
    tong = so_hop_le + so_loai
    if tong == 0:
        return 0.0
    return 100.0 * so_loai / tong


# ------------------------------------------------------------ ghi ket qua
def ghi_csv(ten_tep, du_lieu, i_dm=I_DM):
    """Hieu ung phu: ghi so lieu sach kem trang thai.
       Gay ra FileNotFoundError neu thu muc chua tep khong ton tai."""
    with open(ten_tep, 'w', encoding='utf-8', newline='') as f:
        ghi = csv.DictWriter(f, delimiter=';', lineterminator='\n',
                             fieldnames=['thoi_diem', 'nhiet_do', 'dong_dien',
                                         'do_rung', 'trang_thai'])
        ghi.writeheader()
        for bg in du_lieu:
            dong = bg.copy()                       # khong sua ban ghi goc
            dong['trang_thai'] = phan_loai(bg['nhiet_do'], bg['dong_dien'],
                                           bg['do_rung'], i_dm)
            ghi.writerow(dong)


def bao_cao(du_lieu, nhat_ky):
    """Tra ve danh sach dong bao cao (khong in)."""
    dong = [f'Dong hop le: {len(du_lieu)} | bi loai: {len(nhat_ky)}'
            f' ({ti_le_loai(len(du_lieu), len(nhat_ky)):.1f} %)']
    dong += [f'  loai dong {s:>3}: {ld}' for s, nd, ld in nhat_ky]
    if len(du_lieu) > 0:
        for ten in TRUONG_SO:
            tk = thong_ke([bg[ten] for bg in du_lieu])
            dong.append(f'{ten:<10} min {tk["nho_nhat"]:7.2f}  max {tk["lon_nhat"]:7.2f}'
                        f'  tb {tk["trung_binh"]:7.2f}')
        dong += [f'{tt:<12}: {n}' for tt, n in dem_trang_thai(du_lieu).items()]
    else:
        dong.append('Khong co dong hop le - khong tinh thong ke')
    return dong


def main(ten_tep, tep_ra=None):
    """Chuong trinh chinh. Tra ve 0 neu thanh cong, 1 neu phai dung vi loi tep."""
    try:
        du_lieu, nhat_ky = doc_so_lieu(ten_tep)
    except FileNotFoundError:
        print('LOI: Khong tim thay tep so lieu:', ten_tep)
        print('Chuong trinh dung. Kiem tra lai ten / duong dan tep.')
        return 1
    except UnicodeDecodeError:
        print('LOI: Tep', ten_tep, 'khong phai van ban UTF-8')
        print('Chuong trinh dung. Kiem tra lai tep so lieu.')
        return 1
    print('\n'.join(bao_cao(du_lieu, nhat_ky)))
    if tep_ra is not None:
        try:
            ghi_csv(tep_ra, du_lieu)
        except FileNotFoundError:
            print('LOI: Khong ghi duoc', tep_ra, '- thu muc khong ton tai')
            return 1
        print('Da ghi', tep_ra)
    return 0
