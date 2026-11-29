
def BoyKiloH():    
    print("BOY KİLO ENDEKSİ(Çıkmak İÇİN Q'e basınız)")
    print("════════════════")
    print("Boy=")
    print("Kilo=")
    print("Sınıflandırma=")
    a=input("Başlayalım mı?(Evet ise Enter hayırsa Q)")
    if a=="Q":
        return
    Boy=float(input("Boyunuz kaç cm?"))/100
    Kilo=float(input("Kilonuz kaç kg?"))

    if Kilo/(Boy**2)<18.5:
        print("BOY KİLO ENDEKSİ")
        print("════════════════")
        print(f"Boy={Boy}m")
        print(f"Kilo={Kilo}kg")
        print(f"Sınıflandırma=Zayıf")
        input()
        BoyKiloH()

    elif 25>Kilo/(Boy**2)>=18.5:
        print("  BOY KİLO ENDEKSİ   ")
        print("═════════════════════")
        print(f"Boy={Boy}m")
        print(f"Kilo={Kilo}kg")
        print(f"Sınıflandırma=Normal")
        input()
        BoyKiloH()       

    elif 25<=Kilo/(Boy**2)<30:
        print("     BOY KİLO ENDEKSİ")
        print("══════════════════════════")
        print(f"Boy={Boy}m")
        print(f"Kilo={Kilo}kg")
        print(f"Sınıflandırma=Fazla Kilo") 
        input()
        BoyKiloH()   

    elif 35>Kilo/(Boy**2)>=30:
        print("      BOY KİLO ENDEKSİ   ")
        print("═══════════════════════════════")
        print(f"Boy={Boy}m")
        print(f"Kilo={Kilo}kg")
        print(f"Sınıflandırma=1.Derece Obezite")   
        input()
        BoyKiloH()

    elif 40>Kilo/(Boy**2)>=35:
        print("      BOY KİLO ENDEKSİ   ")
        print("═══════════════════════════════")
        print(f"Boy={Boy}m")
        print(f"Kilo={Kilo}kg")
        print(f"Sınıflandırma=2.Derece Obezite")  
        input()
        BoyKiloH()   

    elif Kilo/(Boy**2)>=40:
        print("      BOY KİLO ENDEKSİ   ")
        print("═══════════════════════════════")
        print(f"Boy={Boy}m")
        print(f"Kilo={Kilo}kg")
        print(f"Sınıflandırma=3.Derece Obezite")        
        input()
        BoyKiloH()






