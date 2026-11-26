"""Öncelikli kuyruk (priority queue): en küçük öncelik değeri önce çıkar.

Üç gerçekleştirim:
  1) SiraliListePQ : liste hep sıralı tutulur -> insert O(n), çıkar O(1)
  2) MinHeap       : ikili yığın (binary heap), elle yazılmış
                     -> insert O(log n), çıkar O(log n), en küçüğe bak O(1)
  3) heapq         : Python'un hazır ikili yığın modülü
Dizi üzerinde yığın: i. düğümün çocukları 2i+1 ve 2i+2, ebeveyni (i-1)//2.
"""
import bisect
import heapq
import itertools


class SiraliListePQ:
    def __init__(self):
        self.liste = []                    # (öncelik, eleman) çiftleri, BÜYÜKTEN küçüğe

    def push(self, oncelik, eleman):       # O(n): yer bulmak O(log n), kaydırmak O(n)
        # eşit öncelikliler arasında yeni gelen öne (listenin başına doğru) yerleşir,
        # böylece pop() eşitler arasında önce geleni verir
        i = bisect.bisect_left(self.liste, -oncelik, key=lambda t: -t[0])
        self.liste.insert(i, (oncelik, eleman))

    def pop(self):                         # O(1): en küçük öncelik listenin sonunda
        return self.liste.pop()

    def __len__(self):
        return len(self.liste)


class MinHeap:
    def __init__(self):
        self.a = []

    def push(self, x):                     # O(log n)
        self.a.append(x)
        i = len(self.a) - 1
        while i > 0:                       # yukarı süz (sift up)
            ebeveyn = (i - 1) // 2
            if self.a[i] < self.a[ebeveyn]:
                self.a[i], self.a[ebeveyn] = self.a[ebeveyn], self.a[i]
                i = ebeveyn
            else:
                break

    def pop(self):                         # O(log n)
        if not self.a:
            raise IndexError("Yığın boş")
        en_kucuk = self.a[0]
        son = self.a.pop()
        if self.a:
            self.a[0] = son
            i, n = 0, len(self.a)
            while True:                    # aşağı süz (sift down)
                sol, sag = 2 * i + 1, 2 * i + 2
                k = i
                if sol < n and self.a[sol] < self.a[k]:
                    k = sol
                if sag < n and self.a[sag] < self.a[k]:
                    k = sag
                if k == i:
                    break
                self.a[i], self.a[k] = self.a[k], self.a[i]
                i = k
        return en_kucuk

    def peek(self):                        # O(1)
        return self.a[0]

    def __len__(self):
        return len(self.a)


class OncelikliKuyruk:
    """heapq tabanlı; eşit öncelikte geliş sırasını korur (kararlı)."""

    def __init__(self):
        self.yigin = []
        self.sayac = itertools.count()     # eşitlik bozucu

    def push(self, oncelik, eleman):       # O(log n)
        heapq.heappush(self.yigin, (oncelik, next(self.sayac), eleman))

    def pop(self):                         # O(log n)
        oncelik, _, eleman = heapq.heappop(self.yigin)
        return oncelik, eleman

    def __len__(self):
        return len(self.yigin)


if __name__ == "__main__":
    h = MinHeap()
    for x in [7, 3, 9, 1, 5]:
        h.push(x)
    print("Yığın dizisi:", h.a)            # [1, 3, 9, 7, 5]
    print([h.pop() for _ in range(5)])     # [1, 3, 5, 7, 9]

    acil = OncelikliKuyruk()
    acil.push(3, "Kırık kol")
    acil.push(1, "Kalp krizi")
    acil.push(2, "Yüksek ateş")
    acil.push(1, "Trafik kazası")
    while len(acil):
        print(acil.pop())
    # (1, 'Kalp krizi') (1, 'Trafik kazası') (2, 'Yüksek ateş') (3, 'Kırık kol')
