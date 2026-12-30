#1- 4 tane marka isminden olusan bir liste olusturunuz
marka = ["Lidl", "Netto", "Rema", "365"]

#2- listenin eleman sayisini bulunuz'
yazdir = len(marka)

#3- listenin ilk ve son elemanini bulunuz
yazdir = marka[0]
yazdir = marka[-1]
yazdir = marka[len(marka) - 1]

#4- Lidl elamanini Kvickly ile degistiriniz
marka[marka.index("Lidl")] = "Kvickly"
yazdir =  marka

#5- Rema listenin kacinci elemanidir
yazdir = marka.index("Rema") + 1

#6- Listenin -2. indexindeki degeri nedir
yazdir = marka[-2]

#7- Listenin ilk 3 elemanini yazdiriniz
yazdir = marka[:3]

#8- Listeye Føtex ve Brugsen ekleyiniz
marka = marka + ["Føtex", "Brugsen"]
yazdir = marka

#9- Listenin sondan 2. elemanini siliniz
del marka[-2]

#10- Liste elemanlarini sondan yazdirin
yazdir = marka[::-1]

print(yazdir)
