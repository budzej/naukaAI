import numpy as np

macierz0 = np.zeros((3,3)) #macierz samych zer
#print(macierz0)

macierz1 = np.ones((4,5)) #macierz jednyek
#print(macierz1)

liczby = np.linspace(1,10,5) #równi rozłozone liczby (start,stop,ile)
#print(liczby)

losowe = np.random.randn(5,3)
#print(losowe)

a = np.array([[1,2,3],[4,5,6]])
#print(a.shape) # (2,3) 2-> liczba wierszy, 3-> liczba kolumn
#print(a.ndim) # 2 - liczba wymiarow (2D - macierz)
#print(a.size) #6-> liczba elementow
#print(a.dtype) # int64 -> typ danych w pamięci

b = np.arange(12)
b_2d = b.reshape(3,-1)
print("------")
print(b)
print()
print(b_2d)
print()
print("-----------")
print()
#——----------------—LEKCJA2—----------------——
tablica = np.arange(1,21).reshape(4,5)
print(tablica)
y = tablica[:,-1]
print(y)
print("------")
x = tablica[:,1:5]
print(x,"\n")
tablica[tablica%2==0]=0
print(tablica,"\n")
print(losowe)
b=np.where(losowe<0,0,losowe)
print(b,"\n")
#——----------------—LEKCJA3—----------------——
predykcje = np.random.rand(5,3)
print(predykcje)
print("Średnie każdej kolumny: ", np.mean(predykcje,axis=0))
print("Indeks najwiekszej wartosci kazdego wiersza: ",np.argmax(predykcje,axis=1))

Z = np.random.randn(10,4)
srednia = np.mean(Z,axis=0)
std = np.std(Z,axis=0)
Z_norm = (Z-srednia)/std
print(Z_norm.mean(axis=0))
print()
W = np.random.rand(4,2)
C = Z@W
print(C)
print(C.shape)
