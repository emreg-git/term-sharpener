# Automation (workflows, APIs, scripts)

Line format: **term** · English gloss · tr: Turkish gloss · symptom it fixes

## Symptom → terms

| What people say | Terms to consider |
|---|---|
| "The workflow keeps getting stuck" | timeout, retry, error workflow |
| "It fails sometimes and nobody notices" | error workflow, alerting, logging |
| "It ran twice / sent duplicates" | retry, trigger firing twice, race condition, idempotency key, deduplication |
| "We hit limits" | rate limit, backoff, batching |
| "It's slow" | bottleneck, batching, caching, profiling |
| "Scraping keeps breaking" | official API |
| "It should run when something happens" | webhook, trigger, polling |
| "It should wait for my OK" | human-in-the-loop, approval step |

## Terms

- **trigger** · the event that starts a workflow · tr: iş akışını başlatan olay · "it should start by itself"
- **webhook** · a URL another service calls when something happens · tr: bir şey olunca başka servisin çağırdığı adres · polling is slow or wasteful
- **polling** · checking a source on a timer for new data · tr: kaynağı belli aralıklarla yeni veri için yoklama · delays, wasted runs
- **retry** · trying a failed step again · tr: başarısız adımı yeniden deneme · random failures
- **backoff** · waiting longer between each retry · tr: her denemede bekleme süresini uzatma · retries make it worse
- **timeout** · the longest a step may wait before giving up · tr: bir adımın vazgeçmeden önce en uzun bekleme süresi · stuck runs
- **error workflow** · a separate flow that runs when another one fails · tr: başka akış hata verince çalışan ayrı akış · failures go unnoticed
- **alerting** · sending a message when something fails · tr: bir şey bozulunca mesaj gönderme · nobody notices failures
- **logging** · recording what each run did · tr: her çalışmanın ne yaptığını kaydetme · can't tell what happened
- **idempotency** · running a step twice has the same effect as once · tr: iki kez çalıştırmanın bir kez gibi sonuç vermesi · duplicates
- **deduplication** · skipping items already processed · tr: daha önce işlenmiş öğeleri atlama · duplicates
- **idempotency key** · a unique ID per item, checked before acting · tr: işlemden önce kontrol edilen öğeye özel kimlik · duplicates
- **race condition** · two runs touching the same item at once · tr: iki çalışmanın aynı öğeye aynı anda dokunması · occasional duplicates
- **rate limit** · how many calls a service allows per time window · tr: servisin belli sürede izin verdiği çağrı sayısı · blocked requests
- **batching** · processing items in groups instead of one by one · tr: öğeleri tek tek değil grup halinde işleme · slow or rate-limited
- **official API** · the service's documented data interface, not scraping · tr: servisin belgelenmiş resmî veri arayüzü · scraper breaks
- **human-in-the-loop** · a person approves before the action runs · tr: işlem çalışmadan önce insan onayı · fear of auto-sending
- **approval step** · a workflow step that pauses until someone approves · tr: biri onaylayana kadar bekleyen adım · fear of auto-sending
- **trigger firing twice** · the same event starting two runs · tr: aynı olayın iki çalışma başlatması · duplicates
- **bottleneck** · the step that slows the whole run the most · tr: bütün çalışmayı en çok yavaşlatan adım · it's slow
- **caching** · keeping a result so it isn't computed again · tr: sonucu yeniden hesaplamamak için saklama · repeated slow calls
- **profiling** · measuring where time is spent · tr: zamanın nereye gittiğini ölçme · don't know why it's slow
