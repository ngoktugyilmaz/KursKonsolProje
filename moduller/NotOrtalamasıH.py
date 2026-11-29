
def NotOrtalamasıHProgram():
    print("NOT ORTALAMASI HESAPLAMA(Çıkmak için Q'e basınız)")
    print("════════════════════════")
    print(f"1.Not=")
    print(f"2.Not=")
    print(f"3.Not=")
    print(f"4.Not=")
    print(f"Ortalama=")
    not1=input("1.notunuz nedir?(Notunuz daha girilmemişse Enter a basın)")
    if  not1=="Q":
            return
    not2=input("2.notunuz nedir?(Notunuz daha girilmemişse Enter a basın)")   
    not3=input("3.notunuz nedir?(Notunuz daha girilmemişse Enter a basın)")
    not4=input("4.notunuz nedir?(Notunuz daha girilmemişse Enter a basın)") 
    
    if not2=="":
        print("NOT ORTALAMASI HESAPLAMA")
        print("════════════════════════")
        print(f"1.Not={float(not1)}")
        print(f"2.Not=?")
        print(f"3.Not=?")
        print(f"4.Not=?")
        print(f"Ortalama={float(not1)}")
        input()
        NotOrtalamasıHProgram() 
       

    elif not3=="":
        print("NOT ORTALAMASI HESAPLAMA")
        print("════════════════════════")
        print(f"1.Not={float(not1)}")
        print(f"2.Not={float(not2)}")
        print(f"3.Not=?")
        print(f"4.Not=?")
        print(f"Ortalama={(float(not1)+float(not2))/2}")
        input()
        NotOrtalamasıHProgram()        

    elif not4=="":
        print("NOT ORTALAMASI HESAPLAMA")
        print("════════════════════════")
        print(f"1.Not={float(not1)}")
        print(f"2.Not={float(not2)}")
        print(f"3.Not={float(not3)}")
        print(f"4.Not=?")
        print(f"Ortalama={(float(not1)+float(not2)+float(not3))/3}")          
        input()
        NotOrtalamasıHProgram()        

    else:
        print("NOT ORTALAMASI HESAPLAMA")
        print("════════════════════════")
        print(f"1.Not={float(not1)}")
        print(f"2.Not={float(not2)}")
        print(f"3.Not={float(not3)}")
        print(f"4.Not={float(not4)}")
        print(f"Ortalama={(float(not1)+float(not2)+float(not3)+float(not2))/4}")                 
        input()
        NotOrtalamasıHProgram()         
