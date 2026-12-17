"""Bai 6.10 (TL4) - Chuong trinh giam sat dong co DC-01 voi xu ly ngoai le day du
(tep, chuyen kieu), khang dinh cho ham tinh toan, ma thoat ro rang.

Chay    : python Chuong6_Bai6.10.py [tep_so_lieu.csv] [tep_ket_qua.csv]
          (mac dinh: du_lieu/dong_co_DC01.csv)
Kiem thu: Chuong6_Bai6.10_KiemThu.py
"""


import csv
import os
import sys

I_DM = 50.0
TRUONG_SO = ('nhiet_do', 'dong_dien', 'do_rung')
PHAM_VI = {'nhiet_do': (-40.0, 200.0), 'dong_dien': (0.0, 500.0),
           'do_rung': (0.0, 50.0)}
TRANG_THAI = ('BINH THUONG', 'THEO DOI', 'CANH BAO', 'SU CO')


class LoiDuLieu(Exception):
    """Loi khong the tiep tuc xu ly (tep khong doc / ghi duoc)."""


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
            return None, ('o trong: ' if txt.strip() == '' else 'khong phai so: ') + ten
        thap, cao = PHAM_VI[ten]
        if not thap <= gia_tri <= cao:
            return None, f'ngoai pham vi: {ten}'
        ban_ghi[ten] = gia_tri
    return ban_ghi, None


def doc_so_lieu(ten_tep):
    """Tra ve (du_lieu, nhat_ky). Dong hong KHONG lam dung chuong trinh.
       Gay ra LoiDuLieu (co thong diep) neu tep khong ton tai, khong co quyen
       doc, hoac khong phai van ban UTF-8."""
    du_lieu, nhat_ky, da_gap, qua_tieu_de = [], [], set(), False
    try:
        with open(ten_tep, encoding='utf-8') as f:
            for so_dong, dong in enumerate(f, start=1):
                dong = dong.strip()
                if not dong or dong.startswith('#'):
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
    except FileNotFoundError:
        raise LoiDuLieu(f'Khong tim thay tep so lieu: {ten_tep}') from None
    except PermissionError:
        raise LoiDuLieu(f'Khong co quyen doc tep: {ten_tep}') from None
    except UnicodeDecodeError:
        raise LoiDuLieu(f'Tep {ten_tep} khong phai van ban UTF-8') from None
    return du_lieu, nhat_ky


# ------------------------------------------------------------ tinh toan
def phan_loai(t, i, v, i_dm=I_DM):
    """Gia thiet: t, i, v la so; i_dm > 0. Tra ve trang thai (muc 3.1.4)."""
    assert i_dm > 0, f'phan_loai: i_dm phai duong, nhan {i_dm}'
    assert all(isinstance(x, (int, float)) for x in (t, i, v)), \
        'phan_loai: t, i, v phai la so'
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
    dem = dict.fromkeys(TRANG_THAI, 0)
    for bg in du_lieu:
        dem[phan_loai(bg['nhiet_do'], bg['dong_dien'], bg['do_rung'], i_dm)] += 1
    return dem


def ti_le_loai(so_hop_le, so_loai):
    """Gia thiet: so_hop_le, so_loai la so nguyen >= 0.
       Tra ve phan tram dong bi loai; 0.0 neu khong co dong nao."""
    assert so_hop_le >= 0 and so_loai >= 0, 'ti_le_loai: so dong khong am'
    tong = so_hop_le + so_loai
    return 0.0 if tong == 0 else 100.0 * so_loai / tong


# ------------------------------------------------------------ ghi ket qua
def ghi_csv(ten_tep, du_lieu, i_dm=I_DM):
    """Hieu ung phu: ghi so lieu sach kem trang thai. Gay ra LoiDuLieu neu
       khong ghi duoc (thu muc khong ton tai, tep dang mo khoa...)."""
    try:
        with open(ten_tep, 'w', encoding='utf-8', newline='') as f:
            ghi = csv.writer(f, delimiter=';', lineterminator='\n')
            ghi.writerow(['thoi_diem', *TRUONG_SO, 'trang_thai'])
            for bg in du_lieu:
                ghi.writerow([bg['thoi_diem'], *(bg[t] for t in TRUONG_SO),
                              phan_loai(bg['nhiet_do'], bg['dong_dien'],
                                        bg['do_rung'], i_dm)])
    except OSError as e:
        raise LoiDuLieu(f'Khong ghi duoc {ten_tep}: {e.strerror}') from None


def bao_cao(du_lieu, nhat_ky):
    """Tra ve danh sach dong bao cao (khong in)."""
    dong = [f'Dong hop le: {len(du_lieu)} | bi loai: {len(nhat_ky)}'
            f' ({ti_le_loai(len(du_lieu), len(nhat_ky)):.1f} %)']
    dong += [f'  loai dong {s:>3}: {ld}' for s, _, ld in nhat_ky]
    if du_lieu:
        for ten in TRUONG_SO:
            tk = thong_ke([bg[ten] for bg in du_lieu])
            dong.append(f'{ten:<10} min {tk["nho_nhat"]:7.2f}  max {tk["lon_nhat"]:7.2f}'
                        f'  tb {tk["trung_binh"]:7.2f}')
        dong += [f'{tt:<12}: {n}' for tt, n in dem_trang_thai(du_lieu).items()]
    else:
        dong.append('Khong co dong hop le - khong tinh thong ke')
    return dong


def main(ten_tep, tep_ra=None):
    """Chuong trinh chinh: tra ve ma thoat (0 = thanh cong, 1 = loi)."""
    try:
        du_lieu, nhat_ky = doc_so_lieu(ten_tep)
        print('\n'.join(bao_cao(du_lieu, nhat_ky)))
        if tep_ra:
            ghi_csv(tep_ra, du_lieu)
            print('Da ghi', tep_ra)
    except LoiDuLieu as e:
        print('LOI:', e, file=sys.stderr)
        print('Chuong trinh dung. Kiem tra lai ten / duong dan tep.', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    vao = sys.argv[1] if len(sys.argv) > 1 else os.path.join('du_lieu', 'dong_co_DC01.csv')
    ra = sys.argv[2] if len(sys.argv) > 2 else None
    sys.exit(main(vao, ra))
