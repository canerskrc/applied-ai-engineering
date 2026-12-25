# Applied AI Engineering

[English README](README.md) · [Başlangıç](START_HERE.md)

**Test edilebilir, hata ayıklanabilir ve sürdürülebilir yapay zekâ sistemleri için uygulamalı mühendislik referansı.**

Bu repo, bir LLM'in yalnızca doğru görünen bir cevap üretmesini değil; eksik kanıt, hatalı araç çağrısı, güncel olmayan veri ve servis kesintisi gibi durumlarda sistemin nasıl davranması gerektiğini ele alır. İçerikler İngilizcedir. Örneklerin büyük bölümü Python standart kütüphanesiyle çalışır.

## Hızlı başlangıç

Python 3.10 veya üzeri kurulu olmalı. ZIP'i açtıktan sonra repository kök dizininde:

```bash
python -m unittest discover -s tests -v
python -m examples.run_cases
python -m examples.failure_lab
python -m benchmarks.run
```

Bu komutlar için API anahtarı, model indirme ya da vektör veritabanı gerekmez.

## İçerikler

| Modül | Ne öğreneceksin? |
| --- | --- |
| [Prompt Engineering](prompts/README.md) | Parametrik prompt, çıktı sözleşmesi, doğrulama, belirsizlik |
| [Agent Skills](skills/README.md) | Tekrar kullanılabilir görev prosedürleri |
| [Context Engineering](context-engineering/README.md) | Kanıt seçimi, bütçe, bellek, veri sınırları |
| [Design Patterns](patterns/README.md) | Router, planner-worker, fallback, insan onayı |
| [RAG Engineering](rag-engineering/README.md) | Retrieval, chunking, fusion ve grounding |
| [Agent Engineering](agent-engineering/README.md) | Tool calling, state, sonlandırma ve izinler |
| [Case Studies](cases/README.md) | Altı sentetik sektör problemi |
| [Evaluation](evaluation/README.md) | Altın veri seti, retrieval ve çıktı metrikleri |
| [Failure Lab](failure-lab/README.md) | Beş kontrollü hata ve düzeltme örneği |
| [Production Engineering](production/README.md) | Circuit breaker, rate limiting ve gözlemlenebilirlik |
| [Research to Code](research-to-code/README.md) | Üç bilimsel makaleden mühendislik sonuçları |
| [Decision Atlas](decision-atlas/README.md) | Problemin gerektirdiği mimariyi seçmek |
| [Anti-Patterns](anti-patterns/README.md) | Tekrarlanan tasarım hataları |
| [Cookbook](cookbook/README.md) | Küçük Python uygulamaları |
| [Benchmarks](benchmarks/README.md) | Tekrarlanabilir çevrimdışı deneyler |

## Yaklaşım

- Deterministik bir çözüm yeterliyse önce kod kullan.
- Retrieval kalitesini generation kalitesinden ayrı değerlendir.
- Modelin önerdiği araç çağrısını yetki olarak kabul etme.
- Ölçülmemiş sonucu performans iddiası olarak sunma.
- Kaynak bulunamadığında açıkça çekimser kal.
- Başarısızlık durumunu gizlemek yerine sistemin durumunu görünür kıl.

Örnekler, gerçek müşteri verisi yerine sentetik veri kullanır. Yerel Ollama ile çalışan isteğe bağlı örnekler [ana README](README.md) içinde yer alır. Canlı model testleri, offline test sonuçlarından ayrıdır. Buradaki uygulamalar üretime hazır bir platform veya model doğruluk raporu değildir.

## Katkı

[Katkı kılavuzu](CONTRIBUTING.md), [şablonlar](templates/README.md) ve [yol haritası](ROADMAP.md) üzerinden küçük, doğrulanabilir iyileştirmeler katkı olarak sunulabilir.

Caner Şekerci ve katkı sağlayanlar. [MIT lisansı](LICENSE).
