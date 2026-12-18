# Python ile Kuyruklar: Doğrusal, Dairesel ve Öncelikli

MTK363 Bilgisayar Algoritmalarına Giriş dersi için etkileşimli ders aracı.

**Canlı sayfalar:**
- Kuyruk laboratuvarı: https://guercay.github.io/mtk363-kuyruk-lab/
- Deque, öncelikli kuyruk ve sonek gösterimi: https://guercay.github.io/mtk363-kuyruk-lab/deque.html
- Bağlı listeler (etkileşimli ders notu): https://guercay.github.io/mtk363-kuyruk-lab/bagli_listeler.html
- Bağlı listeler, ders ders Python (kurs): https://guercay.github.io/mtk363-kuyruk-lab/bagli_listeler_kurs.html
- Çift yönlü bağlı listeler, ders ders Python (kurs): https://guercay.github.io/mtk363-kuyruk-lab/cift_yonlu_bagli_listeler.html

## İçerik

- **Laboratuvar:** Doğrusal kuyruk (dizi, front/rear, yalancı taşma), dairesel kuyruk (halka çizimi, `% kapasite` hesabı) ve öncelikli kuyruk (min-heap; ağaç ve dizi gösterimi, takaslar). Her işlemin Python karşılığı ve indis hesabı kayda yazılır.
- **Zaman karmaşıklığı tablosu:** `list.pop(0)`, dizi tabanlı doğrusal kuyruk, dairesel kuyruk, `collections.deque`, sıralı liste ve `heapq`.
- **Ölçümler:** n = 10 000 – 160 000 için gerçek süreler ve n iki katına çıkınca süredeki artış oranı.
- **Mini test:** 7 soru.
- **Bağlı listeler (`bagli_listeler.html`):** Bağlantılar ve referanslar, `is` / `==`, konum değil ilişki, adım adım kod izlemeli bağlı liste laboratuvarı (`LinkedList` ve `DoubleEndedList`: `insert`, `insertLast`, `insertAfter`, `search`, `delete`, `deleteFirst`, dolaşma), istemci programı izi, verimlilik hesaplayıcısı ve 10 soruluk test.

- **Bağlı listeler, ders ders (`bagli_listeler_kurs.html`):** 8 ders + kod bulmacaları + testli kod görevleri (Pyodide) + 12 soruluk final. `Node`, `LinkedList`, `DoubleEndedList`; ekleme, silme, ters çevirme, orta düğüm, Floyd döngü tespiti.
- **Çift yönlü bağlı listeler, ders ders (`cift_yonlu_bagli_listeler.html`):** tarayıcı geçmişi örneği, `DNode` atölyesi, `DoublyLinkedList` (append, prepend, get_node, insert_after/before, remove_node, reverse, is_palindrome), LRU önbellek, bulmacalar, testli görevler ve 12 soruluk final.

## Python dosyaları (`python/` klasörü)

| Dosya | İçerik |
|---|---|
| `dogrusal_kuyruk.py` | `DogrusalKuyruk`, `ListeKuyrugu`, `collections.deque` örneği |
| `dairesel_kuyruk.py` | `DaireselKuyruk` |
| `oncelikli_kuyruk.py` | `SiraliListePQ`, `MinHeap` (elle), `OncelikliKuyruk` (`heapq`, kararlı) |
| `test_ve_olcum.py` | Rastgele doğruluk testleri ve süre ölçümleri |
| `deque/Deque.py` | Dairesel dizi üzerinde çift uçlu kuyruk (`insertLeft`, `insertRight`, `removeLeft`, `removeRight`) |
| `deque/PriorityQueue.py` | Sıralı dizi ile öncelikli kuyruk (ön dizinin sonunda, eşit öncelikte FIFO) |
| `deque/Postfix.py` | İçek → sonek çevirisi ve sonek değerlendirme (yığın ile) |
| `deque/test_all.py` | Rastgele doğruluk testleri |

Çalıştırma: `python3 dairesel_kuyruk.py` gibi; testler ve ölçümler için `python3 test_ve_olcum.py` (Python 3.10+).

Prof. Dr. Haşmet Gürçay · Hacettepe Üniversitesi Matematik Bölümü
