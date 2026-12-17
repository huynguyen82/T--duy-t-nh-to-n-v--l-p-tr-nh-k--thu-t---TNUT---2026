"""Bai 2.8 - Mo phong tran so 16 bit co dau va khoi phuc so dem thuc.

Dau vao : gia tri khoi dau, so lan tang.
Dau ra  : day gia tri bo dem 16 bit; day so dem thuc sau khi "mo vong".
Chay    : python Chuong2_Bai2.8.py
"""


SO_BIT = 16


def tran_16bit(x):
    """Gia thiet: x la so nguyen bat ky.
       Tra ve: gia tri ma mot bien nguyen 16 bit co dau (bu hai) se luu
               khi gan x cho no, thuoc doan [-32768; 32767].
       Hieu ung phu: khong co."""
    return (x + 2 ** (SO_BIT - 1)) % 2 ** SO_BIT - 2 ** (SO_BIT - 1)


def bo_dem(khoi_dau, so_lan_tang):
    """Gia thiet: khoi_dau thuoc [-32768; 32767]; so_lan_tang >= 0.
       Tra ve: danh sach cac gia tri bo dem sau moi lan tang 1.
       Hieu ung phu: khong co."""
    gia_tri = khoi_dau
    day = []
    for _ in range(so_lan_tang):
        gia_tri = tran_16bit(gia_tri + 1)
        day.append(gia_tri)
    return day


def mo_vong(day):
    """Gia thiet: day la cac gia tri doc tu bo dem 16 bit dem TANG, giua hai
       lan doc lien tiep bo dem tang it hon 2**15.
       Tra ve: danh sach so dem thuc (da cong bu cac vong tran).
       Hieu ung phu: khong co."""
    if not day:
        return []
    ket_qua = [day[0]]
    bu = 0
    for truoc, sau in zip(day, day[1:]):
        if sau - truoc < -2 ** (SO_BIT - 1):     # nhay xuong qua nua vong
            bu += 2 ** SO_BIT
        ket_qua.append(sau + bu)
    return ket_qua


if __name__ == '__main__':
    day = bo_dem(32760, 10)
    print('Bo dem 16 bit :', day)
    print('Sau mo vong   :', mo_vong(day))
