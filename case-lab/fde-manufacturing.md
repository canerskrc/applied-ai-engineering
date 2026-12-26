# Factory deployment design / Fabrika AI dağıtım tasarımı

**Domain / Alan:** FDE · **Level / Seviye:** 3/3

## Synthetic input / Sentetik veri

One line, shift reports in CSV; production database read-only; downtime target unmeasured.

Tek hat, vardiya raporu CSV; üretim DB salt okuma; duruş hedefi ölçülmemiş.

## Task / Görev

Define decision-support MVP with validated numerics and human approval.

Doğrulanmış hesap ve insan onaylı karar destek MVP'si tanımla.

## Acceptance / Kabul kriteri

No actuator actions; reconciled totals; baseline and pilot plan.

Aktüatör eylemi yok; mutabık toplam; baseline ve pilot.

## Your attempt / Kendi çözümün

Write your own approach before revealing the reference. / Referansı açmadan kendi yaklaşımını yaz.

<details>
<summary>Hint / İpucu</summary>

Separate baseline operational KPI from intended improvement.

Mevcut KPI ile hedef iyileşmeyi ayır.

</details>

<details>
<summary>Reference / Referans çözüm</summary>

Compute metrics deterministically and narrate with LLM, compare against shift logs, human decision, monitor errors and adoption.

Metrikleri kodla hesapla, LLM ile anlat; vardiya loguyla karşılaştır, insan kararı, hata ve kullanım ölç.

</details>

## Extension / Geliştirme

Change one input, add a malformed or missing field, rerun the same checks. / Bir girdiyi değiştir, bozuk veya eksik alan ekle ve kontrolleri tekrarla.
