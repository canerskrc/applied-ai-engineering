# Review a boundary bug / Sınır hatasını incele

**Domain / Alan:** Software · **Level / Seviye:** 1/3

## Synthetic input / Sentetik veri

Python: def average(xs): return sum(xs)/len(xs)

Python: def average(xs): return sum(xs)/len(xs)

## Task / Görev

Identify edge cases and propose a test without silently changing semantics.

Sınır durumlarını bul; davranışı gizlice değiştirmeden test öner.

## Acceptance / Kabul kriteri

Empty input raises division by zero; explicit contract.

Boş girdi sıfıra bölme; açık sözleşme.

## Your attempt / Kendi çözümün

Write your own approach before revealing the reference. / Referansı açmadan kendi yaklaşımını yaz.

<details>
<summary>Hint / İpucu</summary>

What happens for an empty list?

Boş listede ne olur?

</details>

<details>
<summary>Reference / Referans çözüm</summary>

Test [2,4]→3 and []→defined error. Document empty input behavior before fixing.

[2,4]→3 ve []→tanımlı hata test et. Düzeltmeden önce boş girdi davranışını belgele.

</details>

## Extension / Geliştirme

Change one input, add a malformed or missing field, rerun the same checks. / Bir girdiyi değiştir, bozuk veya eksik alan ekle ve kontrolleri tekrarla.
