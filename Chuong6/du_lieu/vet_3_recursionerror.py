def so_cach_xep(n):
    """So cach xep n thiet bi vao n vi tri: n!"""
    if n == 0:
        return 1
    return n * so_cach_xep(n - 1)


tong_thiet_bi, so_nhom = 10, 4
moi_nhom = tong_thiet_bi / so_nhom
print(so_cach_xep(moi_nhom))
