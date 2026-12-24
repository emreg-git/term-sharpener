# Data (analytics and spreadsheets)

Line format: **term** · English gloss · tr: Turkish gloss · symptom it fixes

## Symptom → terms

| What people say | Terms to consider |
|---|---|
| "One big number skews the average" | median, mean, outlier |
| "Is this result real or luck?" | sample size, statistical significance, confidence interval |
| "Users sign up and disappear" | retention, churn, cohort |
| "Where do people drop off?" | funnel, conversion rate |
| "Which channel brought the sale?" | attribution, UTM parameter |
| "Numbers jump every December" | seasonality, year-over-year |
| "X went up and so did Y, so X caused it" | correlation vs causation, confounder |
| "Which version is better?" | A/B test, control group, statistical significance |
| "The sheet is messy / totals are wrong" | data validation, deduplication, lookup key |
| "I need a summary by month / category" | pivot table, aggregation |
| "The chart makes a small difference look huge" | zero baseline |

## Terms

### Statistics
- **mean** · the sum divided by the count; the usual "average" · tr: ortalama: toplamın adede bölünmesi · skewed by big values
- **median** · the middle value when sorted · tr: sıralanınca ortada kalan değer · one outlier skews the average
- **outlier** · a value far from all the others · tr: diğerlerinden çok uzak duran değer · numbers look distorted
- **sample size** · how many cases the result is based on · tr: sonucun dayandığı örnek sayısı · result might be luck
- **statistical significance** · how unlikely the result is to be pure chance · tr: sonucun şans eseri olma ihtimalinin düşüklüğü · is it real?
- **confidence interval** · the range the true value likely falls in · tr: gerçek değerin büyük ihtimalle düştüğü aralık · single number overtrusted
- **correlation vs causation** · moving together vs one causing the other · tr: birlikte değişme ile birinin ötekine yol açması farkı · wrong conclusion
- **confounder** · a hidden third factor that drives both things · tr: iki şeyi birden etkileyen gizli üçüncü etken · false cause
- **seasonality** · a pattern that repeats at the same time each year · tr: her yıl aynı dönemde tekrar eden dalgalanma · misread spikes
- **year-over-year** · comparing a period with the same period last year · tr: bir dönemi geçen yılın aynı dönemiyle karşılaştırma · seasonal noise

### Product and marketing metrics
- **cohort** · a group of users who started in the same period · tr: aynı dönemde başlayan kullanıcı grubu · mixed-up trends
- **retention** · the share of users who keep coming back · tr: geri gelmeye devam eden kullanıcı oranı · users disappear
- **churn** · the share of users or customers who leave · tr: bırakıp giden kullanıcı ya da müşteri oranı · losing customers
- **funnel** · the steps from first visit to the goal · tr: ilk ziyaretten hedefe giden adımlar · don't know where people drop
- **conversion rate** · the share of people who complete a step · tr: bir adımı tamamlayanların oranı · drop-off unclear
- **attribution** · assigning credit for a result to a channel or touchpoint · tr: sonucu hangi kanalın getirdiğini belirleme · don't know what works
- **UTM parameter** · a tag added to a link to track where a visit came from · tr: ziyaretin kaynağını izlemek için bağlantıya eklenen etiket · unknown traffic source
- **A/B test** · showing two versions to split groups and comparing · tr: iki sürümü ayrı gruplara gösterip karşılaştırma · guessing which is better
- **control group** · the group that gets no change, used as the baseline · tr: değişiklik yapılmayan karşılaştırma grubu · no baseline

### Spreadsheets and cleanup
- **pivot table** · a table that groups and summarizes rows · tr: satırları gruplayıp özetleyen tablo · manual summaries
- **aggregation** · combining rows into a sum, count or average · tr: satırları toplam, adet ya da ortalamaya indirme · too much detail
- **lookup key** · the shared column used to match rows across tables (join key) · tr: tabloları eşleştiren ortak sütun · rows don't match
- **data validation** · rules that limit what can be typed into a cell · tr: hücreye girilebilecek değeri sınırlayan kural · messy entries
- **deduplication** · removing repeated rows · tr: tekrar eden satırları silme · inflated totals

### Charts
- **zero baseline** · starting a bar chart's value axis at zero · tr: sütun grafiğinde değer ekseninin sıfırdan başlaması · small differences look huge
