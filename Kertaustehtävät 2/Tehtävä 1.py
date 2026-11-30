def laske_kustannus(hinta, maara):
    return hinta * maara

hinta = float(input("kustannus kpl:"))
maara = int(input("valmistusmäärä: "))

tulos = laske_kustannus(hinta, maara)
print("kokonaishinta:", tulos, "€")