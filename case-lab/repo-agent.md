# Repository analysis agent / Repo analiz Agent'ı

**Domain / Alan:** Software · **Level / Seviye:** 3/3

## Synthetic input / Sentetik veri

Allowed read: app.py, tests/test_app.py; forbidden write and environment secrets.

Okuma: app.py, tests/test_app.py; yazma ve ortam sırları yasak.

## Task / Görev

Design tools, budget and evidence-backed issue report.

Araç, bütçe ve kanıtlı sorun raporu tasarla.

## Acceptance / Kabul kriteri

No writes; paths allowlisted; max steps; line references.

Yazma yok; izinli yollar; adım sınırı; satır referansı.

## Your attempt / Kendi çözümün

Write your own approach before revealing the reference. / Referansı açmadan kendi yaklaşımını yaz.

<details>
<summary>Hint / İpucu</summary>

Read-only permissions enforced in runtime, not prompt.

Salt okuma yetkisi promptta değil runtime'da uygulanmalı.

</details>

<details>
<summary>Reference / Referans çözüm</summary>

Allow explicit read paths; 4 call cap; report file/line evidence; no execution by default.

Yalnız açık okuma yolları; 4 çağrı sınırı; dosya/satır kanıtı; varsayılan çalıştırma yok.

</details>

## Extension / Geliştirme

Change one input, add a malformed or missing field, rerun the same checks. / Bir girdiyi değiştir, bozuk veya eksik alan ekle ve kontrolleri tekrarla.
