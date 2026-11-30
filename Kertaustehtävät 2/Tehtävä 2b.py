oppilaat = {
    "pekka": ["äidinkieli"],
    "anssi": ["historia"],
    "liisa": ["maantieto"]
}

for nimi, kurssit in oppilaat.items():
    print(nimi, kurssit)

uusi = input("oppilaan nimi: ")
if uusi:
    kurssit = []
    while True:
        k = input("kurssi: ")
        if not k:
            break
        kurssit.append(k)
    oppilaat[uusi] = kurssit

for nimi, kurssit in oppilaat.items():
    print(nimi, kurssit)

def laske_osallistujat(d, kurssi):
    maara = sum(1 for k_lista in d.values() if kurssi in k_lista)
    print("osallistujia:", maara)

laske_osallistujat(oppilaat, input("tee tarkistus: "))