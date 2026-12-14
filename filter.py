liste = [1,2,3,5,6,8,11,17,123,101]

def cift_mi(x):
    if x %2 == 0:
        return True
    return False

ciftler =list(filter(cift_mi, liste))
#print(ciftler)

def iki_basamakli(x):
    if x >= 10 and x <= 100:
        return True
    return False
iki_basamaklilar = list(filter(iki_basamakli, liste))
#print(iki_basamaklilar)


ciftler =list(filter(lambda x: x %2 == 0, liste))
#print(ciftler)

kelimeler = ["ayna", "ayla", "ana", "kalem", "defter", "kazak", "sandalye"]
a_ile_baslayanlar = list(filter(lambda kelime: kelime.startswith("a"), kelimeler))
#print(a_ile_baslayanlar)
icinde_a_gecenler = list(filter(lambda kelime: "a" in kelime, kelimeler))
#print(icinde_a_gecenler)
palindromlar = list(filter(lambda kelime: kelime == kelime[::-1], kelimeler))
#print(palindromlar)

liste = [1, 2,(1,2,3), True, "string", "örnek", {1,2,4}]

stringler = list(filter(lambda x: isinstance(x, str), liste))
#print(stringler)

liste = [{"Ad": "Hakan", "Yas": 20},{"Ad": "Banu", "Yas": 22},{"Ad": "Can", "Yas": 18},{"Ad" : "Anıl", "Yas":28}]
a_ile_baslayan = list(filter(lambda kisi: kisi["Ad"].startswith("A"), liste))
print(a_ile_baslayan)
yirmiden_buyuk = list(filter(lambda kisi: kisi["Yas"] > 20, liste ))
print(yirmiden_buyuk)