def menu():
    print("1-Oyun")
    print("2-çizim")
    secim = input("seçiminiz:")
    if secim == "1":
        print("oyun başlatılıyor...")
        print("oyun başladı")
        print("oyun bitiyor...")
    if secim == "çizim":
        print("çizim başlatılıyor...")
        print("çizim yapılıyor")
        print("çizim bitti")
    if int(secim)< 1 or int >(secim) >2:
        print("hatalı giriş yaptınız")    
def oyunmenu():
    print("Süper Mario")
    print("call of duty")
    print("Counter Strike")
    secim = input("seçiminiz.")
def cizimmenu():
    print("çizim 1")
    print("çizim 2")
menu()
          
