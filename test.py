def konversi(num):
    satuan = ["", "satu", "dua", "tiga", "empat", "lima", "enam", "tujuh", "delapan", "sembilan"]
    puluhan = ["", "", "dua puluh", "tiga puluh", "empat puluh", "lima puluh", "enam puluh", "tujuh puluh", "delapan puluh", "sembilan puluh"]

    ratus, sisa = divmod(num, 100)
    puluh, satu = divmod(sisa, 10)

    hasil = ""
    if ratus: hasil += satuan[ratus] + " ratus "
    if puluh: hasil += puluhan[puluh] + " "
    if satu: hasil += satuan[satu]

    return hasil.strip()

print(konversi(234))