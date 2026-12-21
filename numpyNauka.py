import numpy as np

macierz0 = np.zeros((3,3)) #macierz samych zer
print(macierz0)

macierz1 = np.ones((4,5)) #macierz jednyek
print(macierz1)

liczby = np.linspace(1,10,5) #równi rozłozone liczby (start,stop,ile)
print(liczby)

losowe = np.random.randn(5,3)
print(losowe)

a = np.array([[1,2,3],[4,5,6]])
print(a.shape) # (2,3) 2-> liczba wierszy, 3-> liczba kolumn
print(a.ndim) # 2 - liczba wymiarow (2D - macierz)
print(a.size) #6-> liczba elementow
print(a.dtype) # int64 -> typ danych w pamięci

b = np.arange(12)
b_2d = b.reshape(3,-1)
print("------")
print(b)
print()
print(b_2d)