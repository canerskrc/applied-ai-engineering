# Integrate legacy ERP / Eski ERP'yi entegre et

**Domain / Alan:** FDE · **Level / Seviye:** 3/3

## Synthetic input / Sentetik veri

ERP read inventory API; upstream stale after 15m; write forbidden.

ERP stok okuma API; 15dk sonra eski; yazma yasak.

## Task / Görev

Design adapter contract, mocks and degraded mode.

Adaptör sözleşmesi, mock ve kısıtlı çalışma tasarla.

## Acceptance / Kabul kriteri

Read-only; freshness; timeout; graceful degradation.

Salt okuma; güncellik; timeout; kısıtlı çalışma.

## Your attempt / Kendi çözümün

Write your own approach before revealing the reference. / Referansı açmadan kendi yaklaşımını yaz.

<details>
<summary>Hint / İpucu</summary>

Mock timeout and stale response separately.

Timeout ve eski veriyi ayrı mockla.

</details>

<details>
<summary>Reference / Referans çözüm</summary>

Read adapter with timestamp, explicit timeout, no data on expiry, cached result labeled stale only if policy allows.

Zaman damgalı okuma adaptörü, timeout, süresi geçince veri yok; izin varsa önbelleği eski olarak etiketle.

</details>

## Extension / Geliştirme

Change one input, add a malformed or missing field, rerun the same checks. / Bir girdiyi değiştir, bozuk veya eksik alan ekle ve kontrolleri tekrarla.
