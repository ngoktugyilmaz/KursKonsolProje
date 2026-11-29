def BoyKiloH():    
    print("BOY KİLO ENDEKSİ")
    print("════════════════")
    print("Boy=")
    print("Kilo=")
    print("Sınıflandırma=")
    Boy=float(input("Boyunuz kaç cm?"))/100
    Kilo=float(input("Kilonuz kaç kg?"))
    if Kilo/(Boy**2)<18.5:
        print("BOY KİLO ENDEKSİ")
        print("════════════════")
        print(f"Boy={Boy}m")
        print(f"Kilo={Kilo}kg")
        print(f"Sınıflandırma=Zayıf")
    elif 25>Kilo/(Boy**2)>=18.5:
        print("  BOY KİLO ENDEKSİ   ")
        print("═════════════════════")
        print(f"Boy={Boy}m")
        print(f"Kilo={Kilo}kg")
        print(f"Sınıflandırma=Normal")        
    elif 25<=Kilo/(Boy**2)<30:
        print("     BOY KİLO ENDEKSİ")
        print("══════════════════════════")
        print(f"Boy={Boy}m")
        print(f"Kilo={Kilo}kg")
        print(f"Sınıflandırma=Fazla Kilo")            
    elif 35>Kilo/(Boy**2)>=30:
        print("      BOY KİLO ENDEKSİ   ")
        print("═══════════════════════════════")
        print(f"Boy={Boy}m")
        print(f"Kilo={Kilo}kg")
        print(f"Sınıflandırma=1.Derece Obezite")        
    elif 40>Kilo/(Boy**2)>=35:
        print("      BOY KİLO ENDEKSİ   ")
        print("═══════════════════════════════")
        print(f"Boy={Boy}m")
        print(f"Kilo={Kilo}kg")
        print(f"Sınıflandırma=2.Derece Obezite")        
    elif Kilo/(Boy**2)>=40:
        print("      BOY KİLO ENDEKSİ   ")
        print("═══════════════════════════════")
        print(f"Boy={Boy}m")
        print(f"Kilo={Kilo}kg")
        print(f"Sınıflandırma=3.Derece Obezite")        







