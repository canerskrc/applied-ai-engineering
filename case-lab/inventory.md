# Summarize stock / Stok özeti

**Domain / Alan:** Logistics · **Level / Seviye:** 1/3

## Synthetic input / Sentetik veri

SKU A 12, B 0, C 7; reorder threshold 10.

SKU A 12, B 0, C 7; sipariş eşiği 10.

## Task / Görev

Identify quantities below threshold; no purchase action.

Eşik altındaki adetleri belirle; satın alma yok.

## Acceptance / Kabul kriteri

B and C flagged; A not.

B ve C işaretli; A değil.

## Your attempt / Kendi çözümün

Write your own approach before revealing the reference. / Referansı açmadan kendi yaklaşımını yaz.

<details>
<summary>Hint / İpucu</summary>

Below means strictly less than ten.

Eşik altı, ondan kesin küçük demek.

</details>

<details>
<summary>Reference / Referans çözüm</summary>

B=0, C=7 below threshold. A=12 above. Review before ordering.

B=0, C=7 eşik altı. A=12 üstünde. Sipariş öncesi incele.

</details>

## Extension / Geliştirme

Change one input, add a malformed or missing field, rerun the same checks. / Bir girdiyi değiştir, bozuk veya eksik alan ekle ve kontrolleri tekrarla.
