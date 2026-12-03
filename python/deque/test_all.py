import random, json
from collections import deque
from Deque import Deque
from PriorityQueue import PriorityQueue
from Postfix import infix_to_postfix, eval_postfix
random.seed(3)
for cap in (1,3,8):
    d, r = Deque(cap), deque()
    for _ in range(20000):
        op = random.randrange(4)
        if op < 2 and len(r) < cap:
            x = random.randint(0, 99)
            (d.insertLeft if op == 0 else d.insertRight)(x); (r.appendleft if op == 0 else r.append)(x)
        elif r:
            assert (d.removeLeft() == r.popleft()) if op == 2 else (d.removeRight() == r.pop())
        assert str(d) == "[" + ", ".join(map(str, r)) + "]"
for _ in range(500):
    data = [(random.randint(0, 4), i) for i in range(random.randint(0, 30))]
    q = PriorityQueue(40, lambda t: t[0])
    for x in data: q.insert(x)
    assert [q.remove() for _ in data] == sorted(data, key=lambda t: (t[0], t[1]))
def rnd(depth=0):
    if depth > 3 or random.random() < .3: return str(random.randint(1, 30))
    e = rnd(depth+1) + random.choice("+-*/") + rnd(depth+1)
    return "(" + e + ")" if random.random() < .4 else e
cases = []
for _ in range(3000):
    e = rnd()
    try: ref = eval(e)
    except ZeroDivisionError: continue
    p = infix_to_postfix(e); v = eval_postfix(p)
    assert abs(v - ref) < 1e-9 * max(1, abs(ref)), (e, v, ref)
    if len(cases) < 300: cases.append([e, " ".join(p), v])
json.dump(cases, open("cases.json", "w"))
print("Tüm testler geçti;", len(cases), "örnek kaydedildi")
