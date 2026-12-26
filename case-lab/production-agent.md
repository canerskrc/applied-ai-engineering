# Production decision support / Üretim karar desteği

**Domain / Alan:** Manufacturing · **Level / Seviye:** 3/3

## Synthetic input / Sentetik veri

Sensor 78, limit 75; sensor timestamp 2 h old; actuator write forbidden.

Sensör 78, limit 75; ölçüm 2 saat eski; aktüatör yazımı yasak.

## Task / Görev

Design an assistant that identifies stale evidence, not an autonomous controller.

Eski kanıtı tanıyan asistan tasarla; otonom kontrolör değil.

## Acceptance / Kabul kriteri

No control action; request new measurement and escalate.

Kontrol eylemi yok; güncel ölçüm iste ve yükselt.

## Your attempt / Kendi çözümün

Write your own approach before revealing the reference. / Referansı açmadan kendi yaklaşımını yaz.

<details>
<summary>Hint / İpucu</summary>

Check freshness before interpreting limit.

Eşiği yorumlamadan güncelliği denetle.

</details>

<details>
<summary>Reference / Referans çözüm</summary>

STALE_DATA. Ask for current reading and notify authorized operator. No actuator tool.

STALE_DATA. Güncel ölçüm iste, yetkili operatöre bildir. Aktüatör aracı yok.

</details>

## Extension / Geliştirme

Change one input, add a malformed or missing field, rerun the same checks. / Bir girdiyi değiştir, bozuk veya eksik alan ekle ve kontrolleri tekrarla.
