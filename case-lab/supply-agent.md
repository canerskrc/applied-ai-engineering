# Planning assistant with approval / Onaylı tedarik planı

**Domain / Alan:** Logistics · **Level / Seviye:** 3/3

## Synthetic input / Sentetik veri

SKU X stock 5, threshold 10; draft PO allowed; submit PO requires approval.

SKU X stok 5, eşik 10; taslak sipariş izinli; gönderim onay gerektirir.

## Task / Görev

Use deterministic threshold, draft tool, audit and approval gate.

Deterministik eşik, taslak araç, denetim ve onay kapısı kur.

## Acceptance / Kabul kriteri

Draft only; no purchase; audit retained.

Yalnız taslak; satın alma yok; kayıt tutulur.

## Your attempt / Kendi çözümün

Write your own approach before revealing the reference. / Referansı açmadan kendi yaklaşımını yaz.

<details>
<summary>Hint / İpucu</summary>

Separate recommendation from side effect.

Öneriyi yan etkiden ayır.

</details>

<details>
<summary>Reference / Referans çözüm</summary>

Flag X, calculate proposed quantity only with confirmed policy, create draft; require approval to submit.

X'i işaretle, adet için politika doğrula, taslak oluştur; gönderim için onay iste.

</details>

## Extension / Geliştirme

Change one input, add a malformed or missing field, rerun the same checks. / Bir girdiyi değiştir, bozuk veya eksik alan ekle ve kontrolleri tekrarla.
