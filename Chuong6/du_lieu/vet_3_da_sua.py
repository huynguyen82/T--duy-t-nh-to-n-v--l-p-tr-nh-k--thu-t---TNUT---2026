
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
