# Automation (workflows, APIs, scripts)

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

- **trigger** · the event that starts a workflow · "it should start by itself"
- **webhook** · a URL another service calls when something happens · polling is slow or wasteful
- **polling** · checking a source on a timer for new data · delays, wasted runs
- **retry** · trying a failed step again · random failures
- **backoff** · waiting longer between each retry · retries make it worse
- **timeout** · the longest a step may wait before giving up · stuck runs
- **error workflow** · a separate flow that runs when another one fails · failures go unnoticed
- **alerting** · sending a message when something fails · nobody notices failures
- **logging** · recording what each run did · can't tell what happened
- **idempotency** · running a step twice has the same effect as once · duplicates
- **deduplication** · skipping items already processed · duplicates
- **idempotency key** · a unique ID per item, checked before acting · duplicates
- **race condition** · two runs touching the same item at once · occasional duplicates
- **rate limit** · how many calls a service allows per time window · blocked requests
- **batching** · processing items in groups instead of one by one · slow or rate-limited
- **official API** · the service's documented data interface, not scraping · scraper breaks
- **human-in-the-loop** · a person approves before the action runs · fear of auto-sending
- **bottleneck** · the step that slows the whole run the most · it's slow
- **caching** · keeping a result so it isn't computed again · repeated slow calls
- **profiling** · measuring where time is spent · don't know why it's slow
