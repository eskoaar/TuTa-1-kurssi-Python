def laske_voitto(kustannus, hinta, maara):
    return (hinta - kustannus) * maara

kustannus = float(input("kustannus: "))
hinta = float(input("hinta: "))
maara = int(input("määrä: "))

voitto = laske_voitto(kustannus, hinta, maara)
print("voitto:", voitto, "€")
print("tuotanto on tappiollista!" if voitto < 0 else "tuotanto on kannattavaa!")