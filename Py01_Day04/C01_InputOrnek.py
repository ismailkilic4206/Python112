#Verilen 3 urunun fiyatlar toplamini, kullanicidan almis oldugunuz fiyatlar
#ile degiskenler olusturarak hesaplayip yazdiriniz

# urun 1 = kullanicidan girilen deger + vergi
# urun 2 = kullanicidan girilen deger + vergi
# urun 3 = kullanicidan girilen deger + vergi

# vergi oranlari % olarak kullanicidan alinicaktir


urun1 = int(input("1. Urunun Fiyatini Giriniz: "))
urun2 = int(input("2. Urunun Fiyatini Giriniz: "))
urun3 = int(input("3. Urunun Fiyatini Giriniz: "))
vergi = int(input("Lutfen vergi oranini giriniz: %"))
vergiOrani = vergi/100


vergiDahilFiyatUrun1 = urun1 + urun1 * vergiOrani
vergiDahilFiyatUrun2 = urun2 + urun3 * vergiOrani
vergiDahilFiyatUrun3 = urun3 + urun3 * vergiOrani

siparisToplam = vergiDahilFiyatUrun1 + vergiDahilFiyatUrun2 + vergiDahilFiyatUrun3

print("Siparis edilen 3 urunun fiyatlar toplami:", siparisToplam)