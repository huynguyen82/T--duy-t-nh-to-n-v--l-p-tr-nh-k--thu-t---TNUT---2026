
NGUONG = {'DC-01': 95.0, 'DC-02': 80.0}


def chuan_hoa_ma(ma_tho):
    so = int(ma_tho.upper().replace('DC', '').replace('-', ''))
    return f'DC-{so:02d}'


def tra_nguong(ma):
    return NGUONG[ma]


print(97.0 > tra_nguong(chuan_hoa_ma('dc1')), chuan_hoa_ma('DC-2'))
