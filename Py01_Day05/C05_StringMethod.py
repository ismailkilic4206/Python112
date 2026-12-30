me = "Benim adim Ismail 34 yasindayim ve Ankaraliyim"

#1- tamami buyuk harfle yazin
me = me.upper()

#2- tamamini kucuk harfle yazin
me = me.lower()

#3- her kelimenin ilk harfi buyuk yapin
me = me.title()

#4- sadece ilk kelimenin ilk harini buyuk yapin
me = me.capitalize()

#5- cumleyi bosluklarindan ayirarak yani bir liste elde ediniz
me = me.split(" ")

print(me)

#Benim adim Ismail 34 yasindayim ve Ankaraliyim
#BENIM ADIM ISMAIL 34 YASINDAYIM VE ANKARALIYIM
#benim adim ismail 34 yasindayim ve ankaraliyim
#Benim adim ismail 34 yasindayim ve ankaraliyim
#['Benim', 'adim', 'ismail', '34', 'yasindayim', 've', 'ankaraliyim']