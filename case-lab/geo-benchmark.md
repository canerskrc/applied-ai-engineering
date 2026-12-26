# Build a retrieval benchmark / Retrieval benchmark kur

**Domain / Alan:** GEO · **Level / Seviye:** 3/3

## Synthetic input / Sentetik veri

Three questions with known relevant page IDs; two page variants; relevance labels fixed.

İlgili sayfa ID'leri bilinen 3 soru; iki sayfa varyantı; ilgililik etiketleri sabit.

## Task / Görev

Run lexical retrieval baseline and revised pages; compare Recall@1 and inspect misses.

Sözcüksel retrieval baseline ve yeni sayfalar; Recall@1 karşılaştır, hataları incele.

## Acceptance / Kabul kriteri

Reproducible results, misses reported; no public engine claim.

Tekrarlanabilir sonuç, hatalar raporlu; gerçek arama motoru iddiası yok.

## Your attempt / Kendi çözümün

Write your own approach before revealing the reference. / Referansı açmadan kendi yaklaşımını yaz.

<details>
<summary>Hint / İpucu</summary>

Keep query set and labels fixed; change one variable.

Sorgu ve etiketleri sabit tut; tek değişkeni değiştir.

</details>

<details>
<summary>Reference / Referans çözüm</summary>

Use deterministic token overlap for both variants, report per-query ranking and Recall@1; no extrapolation.

İkisinde deterministik token çakışması, sorgu bazlı sıra ve Recall@1; genelleme yok.

</details>

## Extension / Geliştirme

Change one input, add a malformed or missing field, rerun the same checks. / Bir girdiyi değiştir, bozuk veya eksik alan ekle ve kontrolleri tekrarla.
