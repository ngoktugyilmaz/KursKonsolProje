
def HesapMakinesiMenu():
  print("╔═════════════════════════╗")
  print("║                         ║")
  print("║     HESAP MAKİNASI      ║")
  print("║                         ║")
  print("║ İşlem:                  ║")
  print("║                         ║")
  print("║  1  2  3  %  *          ║")
  print("║  4  5  6  +             ║")
  print("║  7  8  9  -             ║")
  print("║                         ║")
  print("╚═════════════════════════╝")
  sayi1=input("1.Sayiyi girin(Çıkmak için Q'e bas):")
  if sayi1=="Q":
      return
     
  sayi2=int(input("2.Sayiyi girin:"))
  islem=input("İşleminiz nedir?(+,-,*,/)")
  def Toplama():
       T=int(sayi1)+sayi2
       print(f"{T}")
  def Cikarma():
       C=int(sayi1)-sayi2
       print(f"{C}")
  if islem=="+":
     Toplama()
  if islem=="-":
     Cikarma() 
  if islem=="*":
     carpmaS=sayi1*sayi2
     print(f"{int(sayi1)} * {sayi2} = {carpmaS}") 
  if islem=="/":
     bolmeS=sayi1/sayi2
     print(f"{int(sayi1)} / {sayi2} = {bolmeS}")


 
