# Çift uçlu kuyruk (deque, "dek" diye okunur): iki uçtan ekleme ve silme
# Dairesel dizi üzerinde gerçekleştirim; tüm işlemler O(1).

class Deque:
    def __init__(self, size):
        self.__maxSize = size
        self.__que = [None] * size
        self.__front = 0          # en soldaki öğenin indisi
        self.__nItems = 0

    def insertLeft(self, item):
        if self.isFull():
            raise Exception("Deque dolu")
        self.__front = (self.__front - 1) % self.__maxSize
        self.__que[self.__front] = item
        self.__nItems += 1

    def insertRight(self, item):
        if self.isFull():
            raise Exception("Deque dolu")
        rear = (self.__front + self.__nItems) % self.__maxSize
        self.__que[rear] = item
        self.__nItems += 1

    def removeLeft(self):
        if self.isEmpty():
            raise Exception("Deque boş")
        item = self.__que[self.__front]
        self.__que[self.__front] = None
        self.__front = (self.__front + 1) % self.__maxSize
        self.__nItems -= 1
        return item

    def removeRight(self):
        if self.isEmpty():
            raise Exception("Deque boş")
        rear = (self.__front + self.__nItems - 1) % self.__maxSize
        item = self.__que[rear]
        self.__que[rear] = None
        self.__nItems -= 1
        return item

    def peekLeft(self):
        return None if self.isEmpty() else self.__que[self.__front]

    def peekRight(self):
        if self.isEmpty():
            return None
        return self.__que[(self.__front + self.__nItems - 1) % self.__maxSize]

    def isEmpty(self):
        return self.__nItems == 0

    def isFull(self):
        return self.__nItems == self.__maxSize

    def __len__(self):
        return self.__nItems

    def __str__(self):            # soldan sağa
        return "[" + ", ".join(
            str(self.__que[(self.__front + i) % self.__maxSize])
            for i in range(self.__nItems)) + "]"


if __name__ == "__main__":
    d = Deque(6)
    d.insertRight(10); d.insertRight(20); d.insertLeft(5)
    print(d)                                   # [5, 10, 20]

    # Yığın gibi: yalnızca insertLeft / removeLeft  -> LIFO
    s = Deque(5)
    for x in "ABC":
        s.insertLeft(x)
    print([s.removeLeft() for _ in range(3)])  # ['C', 'B', 'A']

    # Kuyruk gibi: insertLeft / removeRight  -> FIFO
    q = Deque(5)
    for x in "ABC":
        q.insertLeft(x)
    print([q.removeRight() for _ in range(3)]) # ['A', 'B', 'C']

    # Python'un hazır yapısı: collections.deque
    from collections import deque
    h = deque()
    h.appendleft(1); h.append(2); h.appendleft(0)
    print(h.popleft(), h.pop(), list(h))       # 0 2 [1]
