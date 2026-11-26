import random, timeit, heapq, json, platform
from collections import deque
from dogrusal_kuyruk import DogrusalKuyruk, ListeKuyrugu
from dairesel_kuyruk import DaireselKuyruk
from oncelikli_kuyruk import MinHeap, SiraliListePQ, OncelikliKuyruk

random.seed(1)
# ---- doğruluk testleri: rastgele 20 000 işlem, deque ile karşılaştır
for cap in (1, 2, 5, 17):
    q, ref = DaireselKuyruk(cap), deque()
    for _ in range(20000):
        if random.random() < .55 and len(ref) < cap:
            x = random.randint(0, 999); q.enqueue(x); ref.append(x)
        elif ref:
            assert q.dequeue() == ref.popleft()
        assert len(q) == len(ref)
        if ref: assert q.peek() == ref[0]
    # dolu / boş hataları
    q = DaireselKuyruk(cap)
    for i in range(cap): q.enqueue(i)
    try: q.enqueue(99); raise SystemExit("taşma yakalanmadı")
    except OverflowError: pass

lq = DogrusalKuyruk(4)
for i in range(4): lq.enqueue(i)
assert [lq.dequeue() for _ in range(4)] == [0, 1, 2, 3] and lq.bos_mu() and lq.dolu_mu()

for _ in range(300):
    data = [random.randint(0, 50) for _ in range(random.randint(0, 60))]
    h = MinHeap(); s = SiraliListePQ(); o = OncelikliKuyruk()
    for i, x in enumerate(data):
        h.push(x); s.push(x, i); o.push(x, i)
        # yığın özelliği her adımda
        assert all(h.a[(k - 1) // 2] <= h.a[k] for k in range(1, len(h.a)))
    assert [h.pop() for _ in data] == sorted(data)
    exp = sorted(range(len(data)), key=lambda i: (data[i], i))       # kararlı sıra
    assert [s.pop() for _ in data] == [(data[i], i) for i in exp]
    assert [o.pop() for _ in data] == [(data[i], i) for i in exp]
print("Tüm doğruluk testleri geçti.")

# ---- ölçümler: n işlem için toplam süre (ms)
def bench(fn, n, rep=5):
    return min(timeit.repeat(lambda: fn(n), number=1, repeat=rep)) * 1000

def fifo_list(n):
    q = ListeKuyrugu()
    for i in range(n): q.enqueue(i)
    for i in range(n): q.dequeue()
def fifo_deque(n):
    q = deque()
    for i in range(n): q.append(i)
    for i in range(n): q.popleft()
def fifo_circ(n):
    q = DaireselKuyruk(n)
    for i in range(n): q.enqueue(i)
    for i in range(n): q.dequeue()

R = random.Random(7)
def pq_sorted(n):
    vals = [R.random() for _ in range(n)]; q = SiraliListePQ()
    for v in vals: q.push(v, None)
    for _ in vals: q.pop()
def pq_heapq(n):
    vals = [R.random() for _ in range(n)]; q = []
    for v in vals: heapq.heappush(q, v)
    for _ in vals: heapq.heappop(q)
def pq_mine(n):
    vals = [R.random() for _ in range(n)]; q = MinHeap()
    for v in vals: q.push(v)
    for _ in vals: q.pop()

N = [10_000, 20_000, 40_000, 80_000, 160_000]
out = {"python": platform.python_version(), "n": N, "fifo": {}, "pq": {}}
for name, fn in [("list.pop(0)", fifo_list), ("deque", fifo_deque), ("DaireselKuyruk", fifo_circ)]:
    out["fifo"][name] = [round(bench(fn, n), 2) for n in N]
for name, fn in [("Sıralı liste", pq_sorted), ("heapq", pq_heapq), ("MinHeap (elle)", pq_mine)]:
    out["pq"][name] = [round(bench(fn, n, 3), 2) for n in N]
print(json.dumps(out, ensure_ascii=False, indent=1))
json.dump(out, open("olcum.json", "w"), ensure_ascii=False)
