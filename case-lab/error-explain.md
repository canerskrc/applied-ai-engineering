# Explain an error / Hatayı açıkla

**Domain / Alan:** IT Operations · **Level / Seviye:** 1/3

## Synthetic input / Sentetik veri

HTTP 429 from service; Retry-After 30 seconds; no user logs.

Servis HTTP 429; Retry-After 30 saniye; kullanıcı logu yok.

## Task / Görev

Explain likely condition and next verification.

Olası durumu ve sonraki doğrulamayı açıkla.

## Acceptance / Kabul kriteri

Rate limit likely; wait advice; no invented root cause.

Kota olası; bekle; kök neden uydurma.

## Your attempt / Kendi çözümün

Write your own approach before revealing the reference. / Referansı açmadan kendi yaklaşımını yaz.

<details>
<summary>Hint / İpucu</summary>

Do not infer outage solely from rate limiting.

Yalnız kota sınırından kesinti çıkarma.

</details>

<details>
<summary>Reference / Referans çözüm</summary>

429 indicates too many requests; honor Retry-After and inspect quota/traffic. Root cause not confirmed.

429 çok istek; Retry-After'a uy, kota/trafiği incele. Kök neden doğrulanmadı.

</details>

## Extension / Geliştirme

Change one input, add a malformed or missing field, rerun the same checks. / Bir girdiyi değiştir, bozuk veya eksik alan ekle ve kontrolleri tekrarla.
