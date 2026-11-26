"""Doğrusal kuyruk (linear queue): FIFO — ilk giren ilk çıkar.

Üç gerçekleştirim:
  1) DogrusalKuyruk  : sabit kapasiteli dizi, front/rear indisleri
  2) ListeKuyrugu    : Python listesi, list.pop(0)  -> dequeue O(n)
  3) collections.deque ile hazır kuyruk           -> her iki uç O(1)
"""
from collections import deque


class DogrusalKuyruk:
    """Sabit kapasiteli dizi üzerinde doğrusal kuyruk.

    front: ilk elemanın indisi, rear: son elemanın indisi.
    Eleman çıkınca front ilerler ama boşalan hücre bir daha kullanılmaz.
    Bu yüzden rear dizinin sonuna gelince, önde boş yer olsa bile
    kuyruk "dolu" görünür (yalancı taşma / false overflow).
    """

    def __init__(self, kapasite):
        self.dizi = [None] * kapasite
        self.kapasite = kapasite
        self.front = 0
        self.rear = -1

    def bos_mu(self):                      # O(1)
        return self.front > self.rear

    def dolu_mu(self):                     # O(1)
        return self.rear == self.kapasite - 1

    def enqueue(self, x):                  # O(1)
        if self.dolu_mu():
            raise OverflowError("Kuyruk dolu (rear dizinin sonunda)")
        self.rear += 1
        self.dizi[self.rear] = x

    def dequeue(self):                     # O(1)
        if self.bos_mu():
            raise IndexError("Kuyruk boş")
        x = self.dizi[self.front]
        self.dizi[self.front] = None
        self.front += 1
        return x

    def peek(self):                        # O(1)
        if self.bos_mu():
            raise IndexError("Kuyruk boş")
        return self.dizi[self.front]

    def __len__(self):
        return self.rear - self.front + 1


class ListeKuyrugu:
    """Python listesiyle kuyruk: kısa ama dequeue O(n)."""

    def __init__(self):
        self.liste = []

    def enqueue(self, x):                  # O(1) amortize
        self.liste.append(x)

    def dequeue(self):                     # O(n): kalan tüm elemanlar bir sola kayar
        return self.liste.pop(0)

    def __len__(self):
        return len(self.liste)


if __name__ == "__main__":
    q = DogrusalKuyruk(5)
    for x in [10, 20, 30, 40, 50]:
        q.enqueue(x)
    print(q.dequeue(), q.dequeue())        # 10 20
    print("Eleman sayısı:", len(q))        # 3
    try:
        q.enqueue(60)                      # önde 2 boş hücre var ama...
    except OverflowError as e:
        print("Hata:", e)                  # yalancı taşma

    d = deque()
    d.append("a"); d.append("b"); d.append("c")
    print(d.popleft(), list(d))            # a ['b', 'c']
