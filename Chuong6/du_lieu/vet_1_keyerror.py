NGUONG = {'DC-01': 95.0, 'DC-02': 80.0}


def chuan_hoa_ma(ma_tho):
    """Doi ma go tat ('dc1') thanh ma chuan ('DC-01')."""
    return ma_tho.upper().replace('DC', 'DC-')


def tra_nguong(ma):
    return NGUONG[ma]


def kiem_tra_thiet_bi(ma_tho, nhiet_do):
    ma = chuan_hoa_ma(ma_tho)
    return nhiet_do > tra_nguong(ma)


print(kiem_tra_thiet_bi('dc1', 97.0))
