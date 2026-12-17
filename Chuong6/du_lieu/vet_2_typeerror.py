def doc_so_lieu(dong):
    """Tach mot dong '78.2;81.5;96.4' thanh danh sach so do."""
    return dong.split(';')


def trung_binh(ds):
    return sum(ds) / len(ds)


so_lieu = doc_so_lieu('78.2;81.5;96.4')
print(trung_binh(so_lieu))
