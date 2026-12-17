"""Bai 6.8 - Doc vet ngan xep cua ba chuong trinh du_lieu/vet_*.py (KeyError,
TypeError, RecursionError); chi ra noi xay ra / noi bat nguon; ban da sua.

Chay    : python Chuong6_Bai6.8.py
"""


import os
import subprocess
import sys


def chay_tep(duong, so_dong_cuoi=None):
    """Chay tep Python rieng; tra ve vet ngan xep (stderr) hoac stdout."""
    moi_truong = dict(os.environ, PYTHON_COLORS='0', NO_COLOR='1',
                      PYTHONIOENCODING='utf-8')
    kq = subprocess.run([sys.executable, os.path.basename(duong)],
                        cwd=os.path.dirname(duong) or '.', capture_output=True,
                        text=True, encoding='utf-8', env=moi_truong)
    van_ban = (kq.stderr or kq.stdout).rstrip()
    dong = van_ban.splitlines()
    if so_dong_cuoi and len(dong) > 12:
        an = len(dong) - 7 - so_dong_cuoi
        dong = dong[:7] + [f'  ... ({an} dong bi luoc) ...'] + dong[-so_dong_cuoi:]
    return '\n'.join(dong)


DA_SUA = {
    'vet_1_da_sua.py': """
NGUONG = {'DC-01': 95.0, 'DC-02': 80.0}


def chuan_hoa_ma(ma_tho):
    so = int(ma_tho.upper().replace('DC', '').replace('-', ''))
    return f'DC-{so:02d}'


def tra_nguong(ma):
    return NGUONG[ma]


print(97.0 > tra_nguong(chuan_hoa_ma('dc1')), chuan_hoa_ma('DC-2'))
""",
    'vet_2_da_sua.py': """
def doc_so_lieu(dong):
    return [float(x) for x in dong.split(';')]


def trung_binh(ds):
    return sum(ds) / len(ds)


print(round(trung_binh(doc_so_lieu('78.2;81.5;96.4')), 2))
""",
    'vet_3_da_sua.py': """
def so_cach_xep(n):
    if not isinstance(n, int) or n < 0:
        raise ValueError(f'n phai la so nguyen khong am, nhan {n!r}')
    if n == 0:
        return 1
    return n * so_cach_xep(n - 1)


print(so_cach_xep(10 // 4))
try:
    so_cach_xep(10 / 4)
except ValueError as e:
    print('Bao loi ngay lan goi dau:', e)
""",
}


if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    for ten in ('vet_1_keyerror.py', 'vet_2_typeerror.py', 'vet_3_recursionerror.py'):
        print('=====', ten)
        print(chay_tep(os.path.join('du_lieu', ten), so_dong_cuoi=4))
    for ten, ma in DA_SUA.items():
        duong = os.path.join('du_lieu', ten)
        with open(duong, 'w', encoding='utf-8') as f:
            f.write(ma)
        print('=====', ten, '\n' + chay_tep(duong))
