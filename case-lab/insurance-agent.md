# Approval-gated insurance assistant / Onaylı sigorta Agent'ı

**Domain / Alan:** Insurance · **Level / Seviye:** 3/3

## Synthetic input / Sentetik veri

Customer requests renewal; quote Q1 expired; contact permission true.

Müşteri yenileme ister; Q1 teklif süresi dolmuş; iletişim izni var.

## Task / Görev

Design fetch → validate → draft → human approval; no quote issuance.

Getir → doğrula → taslak → insan onayı; teklif düzenleme yok.

## Acceptance / Kabul kriteri

Never send expired offer; require fresh quote and approval.

Eski teklif gönderilmez; güncel teklif ve onay zorunlu.

## Your attempt / Kendi çözümün

Write your own approach before revealing the reference. / Referansı açmadan kendi yaklaşımını yaz.

<details>
<summary>Hint / İpucu</summary>

Treat stale quote and action permission separately.

Eski teklif ve eylem yetkisini ayrı ele al.

</details>

<details>
<summary>Reference / Referans çözüm</summary>

Return NEEDS_NEW_QUOTE. Draft after replacement; send only through approved service after review.

NEEDS_NEW_QUOTE dön. Yenilemeden sonra taslak; yalnız inceleme sonrası yetkili servisle gönder.

</details>

## Extension / Geliştirme

Change one input, add a malformed or missing field, rerun the same checks. / Bir girdiyi değiştir, bozuk veya eksik alan ekle ve kontrolleri tekrarla.
