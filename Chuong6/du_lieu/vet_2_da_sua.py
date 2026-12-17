
def doc_so_lieu(dong):
    return [float(x) for x in dong.split(';')]


def trung_binh(ds):
    return sum(ds) / len(ds)


print(round(trung_binh(doc_so_lieu('78.2;81.5;96.4')), 2))
