
morze = {
    'A': '.-', 'B': '-...', 'C': '-.-.',
    'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..',
    'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---',
    'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-',
    'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..',
    '0': '-----', '1': '.----',
    '2': '..---', '3': '...--',
    '4': '....-', '5': '.....',
    '6': '-....', '7': '--...',
    '8': '---..', '9': '----.',
    '.': '.-.-.-', ',': '--..--',
    '?': '..--..', '!': '-.-.--',
    ' ': '/'
}

teskari_morze = {
    qiymat: harf for harf, qiymat in morze.items()
}


def matndan_morzega(matn):
    natija = []

    for harf in matn.upper():
        if harf in morze:
            natija.append(morze[harf])
        else:
            natija.append('?')

    return ' '.join(natija)


def morzedan_matnga(kod):
    natija = []
    sozlar = kod.split(' / ')

    for soz in sozlar:
        harflar = soz.split()

        for belgi in harflar:
            if belgi in teskari_morze:
                natija.append(teskari_morze[belgi])
            else:
                natija.append('?')

        natija.append(' ')

    return ''.join(natija).strip()


def menyu():
    while True:
        print("\n==============================")
        print("   MORZE ALIFBOSI TARJIMONI")
        print("==============================")
        print("1. Matnni Morze kodiga o'tkazish")
        print("2. Morze kodini matnga o'tkazish")
        print("3. Morze alifbosini ko'rish")
        print("4. Dasturdan chiqish")
        print("==============================")

        tanlov = input("Tanlovingizni kiriting: ")

        if tanlov == '1':
            matn = input("Matn kiriting: ")
            print("Morze kodi:", matndan_morzega(matn))

        elif tanlov == '2':
            kod = input("Morze kodini kiriting: ")
            print("Tarjima:", morzedan_matnga(kod))

        elif tanlov == '3':
            for harf, belgi in morze.items():
                print(harf, "=", belgi)

        elif tanlov == '4':
            print("Dastur yakunlandi!")
            break

        else:
            print("Noto'g'ri tanlov!")


if __name__ == "__main__":
    menyu()
