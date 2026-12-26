# On-premise agent pilot / Yerel Agent pilotu

**Domain / Alan:** FDE · **Level / Seviye:** 3/3

## Synthetic input / Sentetik veri

Local LLM, 8GB memory limit, offline docs, tool list read only.

Yerel LLM, 8 GB bellek sınırı, çevrim dışı belge, salt okuma araçları.

## Task / Görev

Design provider adapter, load tests and rollback.

Sağlayıcı adaptörü, yük testi ve geri dönüş tasarla.

## Acceptance / Kabul kriteri

Memory budget, quality baseline, isolation, rollback.

Bellek bütçesi, kalite baseline, izolasyon, geri dönüş.

## Your attempt / Kendi çözümün

Write your own approach before revealing the reference. / Referansı açmadan kendi yaklaşımını yaz.

<details>
<summary>Hint / İpucu</summary>

Do not assert model fits before measurement.

Ölçmeden modelin sığdığını iddia etme.

</details>

<details>
<summary>Reference / Referans çözüm</summary>

Mock runtime first, benchmark candidate local models on target machine, cap context/concurrency, retain previous version.

Önce mock runtime, hedef cihazda modelleri ölç, bağlam/eşzaman sınırı koy, önceki sürümü sakla.

</details>

## Extension / Geliştirme

Change one input, add a malformed or missing field, rerun the same checks. / Bir girdiyi değiştir, bozuk veya eksik alan ekle ve kontrolleri tekrarla.
