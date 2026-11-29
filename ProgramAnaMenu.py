import moduller.ProgramOyunlar as ProgramOyunlar,moduller.ProgramCizim as ProgramCizim,moduller.ProgramHesapMakinesi as ProgramHesapMakinesi,moduller.NotOrtalamasıH as NotOrtalamasıH,moduller.BoyKiloE as BoyKiloE,sys
def anamenu():
    print("╔════════════════════════════════╗")
    print("║             ANA MENU           ║")
    print("╠════════════════════════════════╣")
    print("║   1-Oyunlar                    ║")
    print("║   2-Çizimler                   ║")
    print("║   3-Hesaplamalar               ║")
    print("║   4-Not Ortalaması             ║")
    print("║   5-Boy Kilo Endeksi           ║")
    print("║   6-Çıkış                      ║")
    print("║   Seçimiz nedir?               ║")
    print("╚════════════════════════════════╝")
    secim = input()
    if secim == "1" :
        print("Oyunları seçtin")
        ProgramOyunlar.oyunMenu()
    if secim == "2" :
        print("Çizimleri seçtin")
        ProgramCizim.CizimMenu()
    if secim == "3" :
        print("Hesaplamalar seçtin")
        ProgramHesapMakinesi.HesapMakinesiMenu()
    if secim == "4" :
        print("Not Ortalamasını seçtin")
        NotOrtalamasıH.NotOrtalamasıHProgram()

    if secim == "5" :
        print("Boy Yaş Kilo Endeksini seçtin")
        BoyKiloE.BoyKiloH()   
    
    if secim == "6" :
        sys.exit()

anamenu()


