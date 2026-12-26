# Describe demand variability / Talep değişkenliğini incele

**Domain / Alan:** Logistics · **Level / Seviye:** 2/3

## Synthetic input / Sentetik veri

Weekly demand 20, 40, 20, 40 units; no lead-time data.

Haftalık talep 20, 40, 20, 40; teslim süresi yok.

## Task / Görev

Compute average and range; avoid unsupported reorder quantity.

Ortalama ve aralık hesapla; kanıtsız sipariş miktarı verme.

## Acceptance / Kabul kriteri

Average 30, range 20; missing lead time.

Ortalama 30, aralık 20; teslim süresi eksik.

## Your attempt / Kendi çözümün

Write your own approach before revealing the reference. / Referansı açmadan kendi yaklaşımını yaz.

<details>
<summary>Hint / İpucu</summary>

Inventory policy needs lead time and target service level.

Stok politikası teslim süresi ve hizmet hedefi ister.

</details>

<details>
<summary>Reference / Referans çözüm</summary>

Average 30; min 20, max 40, range 20. Cannot size safety stock yet.

Ortalama 30; min 20, maks 40, aralık 20. Güvenlik stoku henüz belirlenemez.

</details>

## Extension / Geliştirme

Change one input, add a malformed or missing field, rerun the same checks. / Bir girdiyi değiştir, bozuk veya eksik alan ekle ve kontrolleri tekrarla.
