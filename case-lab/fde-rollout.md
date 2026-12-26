# PoC to production migration / PoC'den production'a geçiş

**Domain / Alan:** FDE · **Level / Seviye:** 2/3

## Synthetic input / Sentetik veri

PoC works on 5 demo queries; 20 failures reported in pilot; no regression suite.

PoC 5 demo soruda çalışıyor; pilotta 20 hata bildirildi; regresyon seti yok.

## Task / Görev

Define rollout gates and rollback criteria.

Yayın kapıları ve geri dönüş ölçütlerini tanımla.

## Acceptance / Kabul kriteri

No full launch until held-out tests, monitoring, owner.

Held-out test, izleme ve sahip olmadan tam yayın yok.

## Your attempt / Kendi çözümün

Write your own approach before revealing the reference. / Referansı açmadan kendi yaklaşımını yaz.

<details>
<summary>Hint / İpucu</summary>

Collect failures into an eval suite before expanding traffic.

Trafiği büyütmeden hataları eval setine al.

</details>

<details>
<summary>Reference / Referans çözüm</summary>

Reproduce 20 failures, split development/holdout, set thresholds and canary, assign incident owner and rollback.

20 hatayı tekrar üret, geliştirme/holdout ayır, eşik ve canary belirle, olay sahibi ve rollback ata.

</details>

## Extension / Geliştirme

Change one input, add a malformed or missing field, rerun the same checks. / Bir girdiyi değiştir, bozuk veya eksik alan ekle ve kontrolleri tekrarla.
