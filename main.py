import metodusok

def beker():
    szam = int(input("Add meg az évszámot: "))
    while szam < 1:
        szam = int(input("Helytelen szám! Add meg az évszámot: "))
    return szam

szam = beker()

metodusok.megkeres(szam=szam)