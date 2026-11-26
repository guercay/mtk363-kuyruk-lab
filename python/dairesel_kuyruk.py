"""Dairesel kuyruk (circular queue / ring buffer).

Dizinin sonu başına bağlanmış gibi düşünülür:
    sonraki indis = (indis + 1) % kapasite
Böylece dequeue ile boşalan hücreler yeniden kullanılır,
doğrusal kuyruktaki yalancı taşma ortadan kalkar.
Tüm işlemler O(1).
"""


class DaireselKuyruk:
    def __init__(self, kapasite):
        self.dizi = [None] * kapasite
        self.kapasite = kapasite
        self.front = 0      # ilk elemanın indisi
        self.boyut = 0      # eleman sayısı (dolu/boş ayrımı için)

    def bos_mu(self):                      # O(1)
        return self.boyut == 0

    def dolu_mu(self):                     # O(1)
        return self.boyut == self.kapasite

    def enqueue(self, x):                  # O(1)
        if self.dolu_mu():
            raise OverflowError("Kuyruk dolu")
        rear = (self.front + self.boyut) % self.kapasite
        self.dizi[rear] = x
        self.boyut += 1

    def dequeue(self):                     # O(1)
        if self.bos_mu():
            raise IndexError("Kuyruk boş")
        x = self.dizi[self.front]
        self.dizi[self.front] = None
        self.front = (self.front + 1) % self.kapasite
        self.boyut -= 1
        return x

    def peek(self):                        # O(1)
        if self.bos_mu():
            raise IndexError("Kuyruk boş")
        return self.dizi[self.front]

    @property
    def rear(self):
        return (self.front + self.boyut - 1) % self.kapasite

    def __len__(self):
        return self.boyut

    def __repr__(self):
        return f"DaireselKuyruk(dizi={self.dizi}, front={self.front}, rear={self.rear}, boyut={self.boyut})"


if __name__ == "__main__":
    q = DaireselKuyruk(5)
    for x in [10, 20, 30, 40, 50]:
        q.enqueue(x)
    q.dequeue(); q.dequeue()               # 10 ve 20 çıktı, 0 ve 1 boşaldı
    q.enqueue(60)                          # rear = (2 + 3) % 5 = 0
    q.enqueue(70)                          # rear = (2 + 4) % 5 = 1
    print(q)
    # DaireselKuyruk(dizi=[60, 70, 30, 40, 50], front=2, rear=1, boyut=5)
    print([q.dequeue() for _ in range(5)]) # [30, 40, 50, 60, 70]
