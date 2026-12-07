

liste = [1,2,4,5,7]
def kare_al(x):
    return x * x

liste2 = []
for i in liste:
    liste2.append(kare_al(i))
#print(liste2)

liste3 =map(kare_al, liste)
#print(liste3)

liste = [1,2,3,6,7,9]
liste2 = list(map(lambda x : x * x, liste))
#print(liste2)

liste3 = list(map(lambda x : x ** 3, liste))
#print(liste3)

liste1 = [1,3,4,7,8]
liste2 = [3,5,9,0,1]

def toplam(x,y):
    return x + y
sonuc = list(map(toplam, liste1, liste2))

#print(sonuc)

urunler = [["Ayakkabı", 150], ["Pantolon", 120], ["Gömlek", 100], ["Ceket", 200]]

def indirim_yap(x):
    urun, fiyat = x[0],x[1]
    fiyat = fiyat * (9/10)
    return [urun, fiyat]

sonuc =  list(map(indirim_yap, urunler))
#print(sonuc)

isimler = ["AhMeT", "aYşE", "OnUr", "HÜSeyiN"]

isimler2 = list(map(lambda x : x.lower(), isimler))
print(isimler2)


