# Python ile Kuyruklar: Doğrusal, Dairesel ve Öncelikli

MTK363 Bilgisayar Algoritmalarına Giriş dersi için etkileşimli ders aracı.

**Canlı sayfa:** https://guercay.github.io/mtk363-kuyruk-lab/

## İçerik

- **Laboratuvar:** Doğrusal kuyruk (dizi, front/rear, yalancı taşma), dairesel kuyruk (halka çizimi, `% kapasite` hesabı) ve öncelikli kuyruk (min-heap; ağaç ve dizi gösterimi, takaslar). Her işlemin Python karşılığı ve indis hesabı kayda yazılır.
- **Zaman karmaşıklığı tablosu:** `list.pop(0)`, dizi tabanlı doğrusal kuyruk, dairesel kuyruk, `collections.deque`, sıralı liste ve `heapq`.
- **Ölçümler:** n = 10 000 – 160 000 için gerçek süreler ve n iki katına çıkınca süredeki artış oranı.
- **Mini test:** 7 soru.

## Python dosyaları (`python/` klasörü)

| Dosya | İçerik |
|---|---|
| `dogrusal_kuyruk.py` | `DogrusalKuyruk`, `ListeKuyrugu`, `collections.deque` örneği |
| `dairesel_kuyruk.py` | `DaireselKuyruk` |
| `oncelikli_kuyruk.py` | `SiraliListePQ`, `MinHeap` (elle), `OncelikliKuyruk` (`heapq`, kararlı) |
| `test_ve_olcum.py` | Rastgele doğruluk testleri ve süre ölçümleri |

Çalıştırma: `python3 dairesel_kuyruk.py` gibi; testler ve ölçümler için `python3 test_ve_olcum.py` (Python 3.10+).

Prof. Dr. Haşmet Gürçay · Hacettepe Üniversitesi Matematik Bölümü
