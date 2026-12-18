from functools import reduce 
from math import gcd


#liste = [2,4,6,9]


def toplam(x,y):
    return x + y
#def carpma(x, y):
    return x * y

#sonuc1 = reduce(toplam, liste)
#print(sonuc1)
#sonuc2 = reduce(carpma, liste)
#(sonuc2)

liste1 = [2,4,6,9,16] #ebob(a,b)*ekok(a, b) = a*b  ekok(a,b) = a * b / ebob(a,b)

def ekok(x,y):
    return int((x * y)  / gcd(x,y))

ekok_ = reduce(ekok, liste1)
#print(ekok_)


def tas_makas(x, y):
    kume = {x, y}
    if x == y:
        return x
    if kume == {"taş", "makas"}:
        return "taş"
    if kume == {"taş", "kağıt"}:
        return "kağıt"
    if kume == {"makas", "kağıt"}:
        return "makas"
liste = ["taş", "makas","taş", "kağıt", "taş"]
sonuc = reduce(tas_makas, liste)
print(sonuc)
        