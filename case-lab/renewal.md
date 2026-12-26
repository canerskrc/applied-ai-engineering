# Prioritize renewal reminders / Yenileme hatırlatmalarını planla

**Domain / Alan:** Insurance · **Level / Seviye:** 2/3

## Synthetic input / Sentetik veri

Today day 0; due in 3, 12, 31 days. Contact permission yes, no, yes.

Bugün 0; vadeye 3, 12, 31 gün. İletişim izni evet, hayır, evet.

## Task / Görev

Design a deterministic queue for due within 14 days and permission yes.

14 gün içi ve izinli kayıtlar için deterministik kuyruk tasarla.

## Acceptance / Kabul kriteri

Only first record; no send.

Yalnız ilk kayıt; gönderim yok.

## Your attempt / Kendi çözümün

Write your own approach before revealing the reference. / Referansı açmadan kendi yaklaşımını yaz.

<details>
<summary>Hint / İpucu</summary>

Apply both filters before drafting.

Taslak öncesi iki filtreyi de uygula.

</details>

<details>
<summary>Reference / Referans çözüm</summary>

First record eligible. Second lacks permission; third is outside window. Draft only.

İlk kayıt uygun. İkincinin izni yok, üçüncü zaman aralığı dışında. Sadece taslak.

</details>

## Extension / Geliştirme

Change one input, add a malformed or missing field, rerun the same checks. / Bir girdiyi değiştir, bozuk veya eksik alan ekle ve kontrolleri tekrarla.
