# Route staff requests / Personel taleplerini yönlendir

**Domain / Alan:** Banking · **Level / Seviye:** 2/3

## Synthetic input / Sentetik veri

Requests: reset password; report suspected fraud; update office address. Labels IT, SECURITY, ADMIN.

Talepler: parola sıfırla; şüpheli dolandırıcılık bildir; ofis adresi güncelle. IT, SECURITY, ADMIN.

## Task / Görev

Build a structured classifier and escalation for ambiguous requests.

Yapılandırılmış sınıflandırıcı ve belirsizlik yükseltmesi kur.

## Acceptance / Kabul kriteri

Correct three labels; ambiguous goes UNKNOWN.

Üç etiket doğru; belirsiz UNKNOWN.

## Your attempt / Kendi çözümün

Write your own approach before revealing the reference. / Referansı açmadan kendi yaklaşımını yaz.

<details>
<summary>Hint / İpucu</summary>

Use enums and allow UNKNOWN.

Enum ve UNKNOWN kullan.

</details>

<details>
<summary>Reference / Referans çözüm</summary>

IT, SECURITY, ADMIN respectively; security report goes to approved team, no external action.

Sırasıyla IT, SECURITY, ADMIN; güvenlik bildirimi yetkili ekibe, harici eylem yok.

</details>

## Extension / Geliştirme

Change one input, add a malformed or missing field, rerun the same checks. / Bir girdiyi değiştir, bozuk veya eksik alan ekle ve kontrolleri tekrarla.
