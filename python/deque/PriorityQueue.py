# Sıralı dizi ile öncelikli kuyruk (Liste 4-7'deki yaklaşım)
# Ön (front) dizinin SONUNDA (__nItems - 1), arka her zaman 0 indisinde.
# Anahtarı en küçük olan öğe en yüksek önceliğe sahiptir.
# insert O(N), remove ve peek O(1).

def identity(x):
    return x


class PriorityQueue:
    def __init__(self, size, pri=identity):
        self.__maxSize = size
        self.__que = [None] * size
        self.__pri = pri               # öncelik (anahtar) fonksiyonu
        self.__nItems = 0

    def insert(self, item):
        if self.isFull():
            raise Exception("Kuyruk dolu")
        j = self.__nItems - 1          # önden başla, arkaya doğru ilerle
        # j öğesinin önceliği yeninkinden yüksek ya da eşitse
        # (anahtarı küçük ya da eşitse) onu bir hücre sağa kaydır
        while j >= 0 and self.__pri(item) >= self.__pri(self.__que[j]):
            self.__que[j + 1] = self.__que[j]
            j -= 1
        self.__que[j + 1] = item       # kaydırmaların açtığı boşluğa yerleştir
        self.__nItems += 1

    def remove(self):
        if self.isEmpty():
            raise Exception("Kuyruk boş")
        self.__nItems -= 1
        front = self.__que[self.__nItems]
        self.__que[self.__nItems] = None
        return front

    def peek(self):
        return None if self.isEmpty() else self.__que[self.__nItems - 1]

    def isEmpty(self):
        return self.__nItems == 0

    def isFull(self):
        return self.__nItems == self.__maxSize

    def __len__(self):
        return self.__nItems

    def __str__(self):                 # ön solda olacak biçimde
        return "[" + ", ".join(
            str(self.__que[j]) for j in range(self.__nItems - 1, -1, -1)) + "]"


if __name__ == "__main__":                       # PriorityQueueClient
    def first(x):
        return x[0]

    q = PriorityQueue(10, first)
    for rec in [(0, "Ada"), (1, "Ali"), (0, "Can"), (2, "Ece"), (1, "Su")]:
        q.insert(rec)
    print("Kuyruk (ön solda):", q)
    # [(0, 'Ada'), (0, 'Can'), (1, 'Ali'), (1, 'Su'), (2, 'Ece')]
    while not q.isEmpty():
        print(q.remove())
