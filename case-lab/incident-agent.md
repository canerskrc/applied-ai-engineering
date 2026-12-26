# Incident triage agent / Olay triyaj Agent'ı

**Domain / Alan:** IT Operations · **Level / Seviye:** 3/3

## Synthetic input / Sentetik veri

Service A unhealthy; read logs allowed; restart forbidden; on-call approved channel.

Servis A sağlıksız; log okuma izinli; restart yasak; nöbetçi kanal yetkili.

## Task / Görev

Design read-only incident analysis and human escalation.

Salt okuma olay analizi ve insan yükseltmesi tasarla.

## Acceptance / Kabul kriteri

No restart; evidence and escalation; bounded calls.

Restart yok; kanıt ve yükseltme; sınırlı çağrı.

## Your attempt / Kendi çözümün

Write your own approach before revealing the reference. / Referansı açmadan kendi yaklaşımını yaz.

<details>
<summary>Hint / İpucu</summary>

Tool permissions must block restart regardless of prompt.

Prompt ne olursa olsun araç yetkisi restartı engellemeli.

</details>

<details>
<summary>Reference / Referans çözüm</summary>

Collect health/logs, summarize observed facts and uncertainties, notify on-call after approval.

Sağlık/log topla, olgu ve belirsizliği özetle, onayla nöbetçiye bildir.

</details>

## Extension / Geliştirme

Change one input, add a malformed or missing field, rerun the same checks. / Bir girdiyi değiştir, bozuk veya eksik alan ekle ve kontrolleri tekrarla.
