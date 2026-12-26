# Correlate incident logs / Olay loglarını ilişkilendir

**Domain / Alan:** IT Operations · **Level / Seviye:** 2/3

## Synthetic input / Sentetik veri

09:01 deploy; 09:03 5xx rises; 09:05 DB pool exhausted. No other telemetry.

09:01 dağıtım; 09:03 5xx artışı; 09:05 DB havuzu tükendi. Ek telemetri yok.

## Task / Görev

Build timeline and distinguish hypothesis from evidence.

Zaman çizelgesi oluştur; hipotezi kanıttan ayır.

## Acceptance / Kabul kriteri

Chronological events; deploy hypothesis only; request metrics.

Sıralı olaylar; deploy hipotez; metrik iste.

## Your attempt / Kendi çözümün

Write your own approach before revealing the reference. / Referansı açmadan kendi yaklaşımını yaz.

<details>
<summary>Hint / İpucu</summary>

Temporal correlation is not causation.

Zamansal ilişki nedensellik değildir.

</details>

<details>
<summary>Reference / Referans çözüm</summary>

Deploy preceded errors, pool exhausted later. Check traces, connection counts, and diff before concluding.

Deploy hatalardan önce, havuz sonra tükendi. Sonuçtan önce trace, bağlantı ve diff incele.

</details>

## Extension / Geliştirme

Change one input, add a malformed or missing field, rerun the same checks. / Bir girdiyi değiştir, bozuk veya eksik alan ekle ve kontrolleri tekrarla.
