# Applied AI Engineering

**Learn AI. Build systems. Verify everything.**

Yapay zekâyı ilk kez kullanmaktan güvenilir sistemler geliştirmeye kadar uzanan açık, uygulamalı bir öğrenme ortamı. Hazır prompt ezberletmek yerine problem tanımlamayı, yöntem seçmeyi, çözüm geliştirmeyi ve ölçmeyi öğretir.

[English README](README.en.md) · [Başlangıç rehberi](START_HERE.md) · [İnteraktif HTML](docs/index.html) · [Öğrenme yolları](learning/README.md) · [Vaka laboratuvarı](case-lab/README.md)

## v0.3.0 — Learning & Engineering Platform

- **9 öğrenme yolu / 52 çift dilli ders:** AI Foundations, Prompt Engineering, Context & RAG, Applied AI & Workflows, Agent Engineering, Reliable AI Systems, Research Lab, FDE, GEO.
- **40 sentetik vaka:** problem, girdi, görev, kademeli ipucu, kabul ölçütü ve referans çözüm. Önce kendi çözümünü geliştir.
- **Karar Atlası:** ne öğrenmeli, hangi mimari seçilmeli? En sade işe yarayan çözümden başla.
- **Agent Lab:** tool calling, policy, state, retrieval config, skills, MCP, planner/executor, approval, budget, trace, çoklu Agent.
- **FDE:** keşif, kapsam, entegrasyon, pilot, ölçüm ve devir.
- **GEO:** içerik/varlık, kaynak, retrieval, şema ve görünürlük deneyleri.
- **Prompt Experiment Lab, Failure Lab, Career Atlas ve Instructor Mode.**
- Önceki **74 prompt şablonu**, skill'ler, 153 referans kaynağı ve örnek Python kodları korunur; yeni ders/vaka içeriği ve arayüz EN/TR.

## Kurulum

HTML'yi doğrudan aç veya statik servis üzerinden aç:

```bash
python -m http.server 8000 --directory docs
```

Tarayıcıda `http://localhost:8000`. Harici API çağrısı yok; HTML tek dosya çalışır. Öğrenme ilerlemesi ve notlar tarayıcıda öz değerlendirme olarak tutulur; hassas veri eklemeyin.

Python 3.10+ ile (temel uygulamalar bağımlılıksız):

```bash
python -m unittest discover -s tests -v
python -m examples.harness_demo
python -m examples.fde_pilot
python -m benchmarks.geo_retrieval
python -m benchmarks.run
```

## Mühendislik modülleri

| Alan | Kaynak |
|---|---|
| Prompt teknikleri ve becerileri | [Teknikler](prompt-techniques/README.md), [Beceriler](prompt-skills/README.md), [Prompt library](prompts/README.md) |
| Case prompt workflows | [Case prompts](case-prompts/README.md) |
| Context ve RAG | [Context](context-engineering/README.md), [RAG](rag-engineering/README.md) |
| Agent ve skills | [Agent lab](agent-lab/README.md), [Agent notes](agent-engineering/README.md), [Skills](skills/README.md) |
| FDE ve GEO | [FDE](fde-engineering/README.md), [GEO](geo-engineering/README.md) |
| Güvenilirlik | [Evaluation](evaluation/README.md), [Failure Lab](failure-lab/README.md), [Production](production/README.md) |
| Mimari ve Python | [Patterns](patterns/README.md), [Decision Atlas](decision-atlas/README.md), [Cookbook](cookbook/README.md), [Anti-Patterns](anti-patterns/README.md) |
| Deneyler | [Research to Code](research-to-code/README.md), [Benchmarks](benchmarks/README.md) |

## Sürdürülebilir içerik

Core, Conditional, Experimental, Legacy/Deprecated durumları ayırt edilir. Eski teknik sırf yaşından dolayı geçersiz sayılmaz. [Müfredat kaynakları](curriculum/README.md) ve kaynak listesi düzenlenebilir; değerlendirmeleri aynı fixture üzerinde ölç. 2027+ bir tasarım hedefidir, geleceğe dair test veya performans iddiası değildir.

Yeni platform yerel, mock ve sentetik örneklerle çalışır. Gerçek model performansı, internet arama görünürlüğü ve production uygunluğu bu deneylerle kanıtlanmış değildir. [Doğrulama kapsamı](docs/validation.md).

## Katkı

[CONTRIBUTING](CONTRIBUTING.md) · [SECURITY](SECURITY.md) · [Roadmap](ROADMAP.md) · [License](LICENSE)
