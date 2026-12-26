# Enterprise RAG deployment / Kurumsal RAG dağıtımı

**Domain / Alan:** FDE · **Level / Seviye:** 3/3

## Synthetic input / Sentetik veri

300 staff, local-only docs, role ACL, target pilot latency <3 s, no baseline yet.

300 personel, belge yerel, rol ACL, pilot hedefi <3 s, baseline yok.

## Task / Görev

Produce discovery, design, pilot eval and handover plan.

Keşif, mimari, pilot eval ve devir planı üret.

## Acceptance / Kabul kriteri

ACL, synthetic eval, measured latency plan, fallback, owners.

ACL, sentetik eval, gecikme ölçüm planı, fallback ve sahipler.

## Your attempt / Kendi çözümün

Write your own approach before revealing the reference. / Referansı açmadan kendi yaklaşımını yaz.

<details>
<summary>Hint / İpucu</summary>

Target is not measured result; include tests for unauthorized documents.

Hedef ölçüm değil; yetkisiz belge testi ekle.

</details>

<details>
<summary>Reference / Referans çözüm</summary>

Local retrieval before generation, ACL filter, 30 synthetic questions including negative cases, p95 measure, pilot rollback and owner.

Üretim öncesi yerel retrieval, ACL filtre, negatif dahil 30 sentetik soru, p95 ölçümü, pilot geri dönüş ve sahip.

</details>

## Extension / Geliştirme

Change one input, add a malformed or missing field, rerun the same checks. / Bir girdiyi değiştir, bozuk veya eksik alan ekle ve kontrolleri tekrarla.
