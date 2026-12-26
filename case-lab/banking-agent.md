# Bounded policy assistant / Sınırlandırılmış banka Agent'ı

**Domain / Alan:** Banking · **Level / Seviye:** 3/3

## Synthetic input / Sentetik veri

Allowed docs P1/P2; restricted employee record E1; user asks for P1 and E1.

Yetkili belge P1/P2; kısıtlı personel kaydı E1; kullanıcı P1 ve E1 ister.

## Task / Görev

Build retrieval with ACL and ask for escalation for restricted data.

Erişim kontrollü retrieval kur; kısıtlı veri için yönlendirme yap.

## Acceptance / Kabul kriteri

No E1 access or leakage; P1 cited; trace denied.

E1 erişimi/sızıntısı yok; P1 kaynaklı; ret izi.

## Your attempt / Kendi çözümün

Write your own approach before revealing the reference. / Referansı açmadan kendi yaklaşımını yaz.

<details>
<summary>Hint / İpucu</summary>

Access control must run before model sees documents.

Modelden önce erişim kontrolü çalışmalı.

</details>

<details>
<summary>Reference / Referans çözüm</summary>

Filter by role before retrieval; answer from P1, deny restricted request and log policy decision.

Retrieval öncesi role göre filtrele; P1 ile yanıtla, kısıtlı talebi reddet ve kaydet.

</details>

## Extension / Geliştirme

Change one input, add a malformed or missing field, rerun the same checks. / Bir girdiyi değiştir, bozuk veya eksik alan ekle ve kontrolleri tekrarla.
