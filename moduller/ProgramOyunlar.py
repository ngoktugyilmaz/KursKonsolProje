import random,sys
def adam_asmaca():
    kelimeler = ["elma", "kalem", "masa", "kitap", "araba"]
    kelime = random.choice(kelimeler)
    bilinen = []
    hak = 6

    while hak > 0:
        ekran = ""
        for harf in kelime:
            if harf in bilinen:
                ekran += harf + " "
            else:
                ekran += "_ "
        print("\nKelime:", ekran)
        print("Kalan hak:", hak)

        if "_" not in ekran:
            print("Kazandın! Kelime:", kelime)
            return

        tahmin = input("Bir harf gir: ").lower()
        if tahmin in bilinen:
            print("Bu harfi zaten söyledin.")
        elif tahmin in kelime:
            bilinen.append(tahmin)
            print("Doğru harf!")
        else:
            bilinen.append(tahmin)
            hak -= 1
            print("Yanlış harf!")

    print("Kaybettin! Kelime:", kelime)


def tas_kagit_makas():
    secenekler = ["taş", "kağıt", "makas"]
    ben = 0
    pc = 0

    while True:
        print(f"\nSkor - Sen: {ben} | PC: {pc}")
        secim = input("Taş, kağıt, makas veya çıkış: ").lower()

        if secim == "çıkış":
            break
        if secim not in secenekler:
            print("Geçersiz seçim.")
            continue

        pc_secim = random.choice(secenekler)
        print("PC seçimi:", pc_secim)

        if secim == pc_secim:
            print("Berabere!")
        elif (
            (secim == "taş" and pc_secim == "makas")
            or (secim == "kağıt" and pc_secim == "taş")
            or (secim == "makas" and pc_secim == "kağıt")
        ):
            print("Sen kazandın!")
            ben += 1
        else:
            print("PC kazandı!")
            pc += 1
def oyunMenu():
    print("╔════════════════════════════════╗")
    print("║      OYUNLAR MENUSU            ║")
    print("╠════════════════════════════════╣")
    print("║   1-Adam asmaca                ║")
    print("║   2-Taş-kağıt-makas            ║")
    print("║   3-Çıkış                      ║")
    print("║   4-Ana Menu                   ║")
    print("║   Seçimiz nedir?               ║")
    print("╚════════════════════════════════╝")
    secim = input()
    if secim == "1" :
        print("Adam Asmacayı seçtin")
        adam_asmaca()
    if secim == "2" :
        print("Taş Kağı Makası seçtin")
        tas_kagit_makas()
    if secim == "3":
        sys.exit()

    if secim == "4":
        return
      