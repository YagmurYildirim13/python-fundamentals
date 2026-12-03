kare_al = lambda x : x * x
#print(kare_al(2))

kup_al = lambda x : x ** 3
#print(kup_al(4))

toplam = lambda x, y : x + y
#print(toplam(5, 8))

genel_toplam = lambda *args :  sum(args)
#print(genel_toplam(2,3,4,5))

#print((lambda x, y, z : x * y + z)(4, 9 , 3))
#print((lambda *args : sum(args) / len(args))(2,3,4,5,8,7))



liste = [("Ali", 20),("Veli" ,19), ("Emel", 30),("Hakan",24), ("Cenk", 27)]
liste.sort(key = lambda x : x[1])
#print(liste)

liste2 = [{"Ad" : "Ahmet", "Soyad" : "Calışkan", "Yaş" : 25}],[{"Ad" : "Mehmet", "Soyad" :" Uzun", "Yaş" : 22}], [{"Ad" : "Duru", "Soyad" : "Yıldız", "Yaş" : 27}]
liste2.sort(key = lambda x : x["Soyad"])
