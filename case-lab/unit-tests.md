# Generate boundary tests / Sınır testleri yaz

**Domain / Alan:** Software · **Level / Seviye:** 2/3

## Synthetic input / Sentetik veri

Rule: discount 10% only if quantity >= 5 and item is eligible.

Kural: adet >= 5 ve ürün uygun ise %10 indirim.

## Task / Görev

Design positive, negative, boundary and malformed tests.

Pozitif, negatif, sınır ve bozuk giriş testleri kur.

## Acceptance / Kabul kriteri

4/true none; 5/true 10%; 5/false none; invalid rejected.

4/evet yok; 5/evet %10; 5/hayır yok; geçersiz reddedilir.

## Your attempt / Kendi çözümün

Write your own approach before revealing the reference. / Referansı açmadan kendi yaklaşımını yaz.

<details>
<summary>Hint / İpucu</summary>

Test the conjunction, not merely quantity.

Sadece adedi değil iki koşulun birleşimini test et.

</details>

<details>
<summary>Reference / Referans çözüm</summary>

Use the four cases plus 6/true and negative quantity validation.

Dört vakaya 6/evet ve negatif adet doğrulaması ekle.

</details>

## Extension / Geliştirme

Change one input, add a malformed or missing field, rerun the same checks. / Bir girdiyi değiştir, bozuk veya eksik alan ekle ve kontrolleri tekrarla.
