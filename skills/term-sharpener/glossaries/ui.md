# UI and web design

Line format: **term** · English gloss · tr: Turkish gloss · symptom it fixes

## Symptom → terms

| What people say | Terms to consider |
|---|---|
| "It feels cramped" | line-height, padding, spacing |
| "Hard to tap on the phone" | hit area, touch target size |
| "It looks AI-made / generic" | template look, boxed information, obvious palette, default gradient, stock imagery (see the opinionated section) |
| "It's boring / flat" | rhythm change, breaking the grid, asymmetric layout, poster typography |
| "Things look pasted on" | contact shadow, drop shadow |
| "I can't tell what matters" | hierarchy |
| "It breaks on mobile" | breakpoint |
| "Keyboard users get lost" | focus ring |
| "The numbers shake while the timer runs" | tabular figures |
| "The icon looks off-center in its button" | optical centering |
| "The corners look wrong, one box inside another" | concentric corners |
| "I can't read the text on the photo" | scrim |
| "The price and the small text next to it don't line up" | baseline alignment |
| "I can't tell which price goes with which item" | proximity |
| "One word is left alone on the last line of the heading" | balanced heading |
| "In dark mode the popup blends into the page" | surface elevation |

## Terms

- **line-height** · the vertical space between lines of text · tr: satır arası boşluk · text feels cramped
- **padding** · space inside a box, between its edge and content · tr: kutunun iç kenar boşluğu · cramped boxes
- **spacing** · space between separate elements · tr: öğeler arası boşluk · cramped or cluttered layout
- **hit area** · the tappable region, which can be bigger than the visible dot · tr: dokunulabilen alan, görünen kısımdan büyük olabilir · hard to tap
- **touch target size** · the minimum tappable size, about 44-48 px · tr: en küçük dokunma alanı ölçüsü · hard to tap
- **hierarchy** · visual weight that shows what matters first · tr: önce neyin görüleceğini belirleyen görsel ağırlık · nothing stands out
- **breakpoint** · the screen width where the layout changes · tr: düzenin değiştiği ekran genişliği · breaks on mobile
- **focus ring** · the outline around the element reached by keyboard · tr: klavyeyle seçilen öğenin çevresindeki çerçeve · keyboard users lost
- **placeholder** · faint sample text inside an input; not a label · tr: giriş kutusundaki soluk örnek yazı · form confusion
- **poster typography** · huge headlines where the type itself is the visual · tr: yazının kendisinin görsel olduğu dev başlıklar · flat page
- **asymmetric layout** · placing elements off-center on purpose · tr: bilerek ortadan kaydırılmış yerleşim · rigid, boring layout
- **breaking the grid** · letting one element cross the column structure · tr: bir öğeyi sütun düzeninin dışına taşırma · rigid layout
- **rhythm change** · varying section size and density to give pace · tr: bölüm boyu ve yoğunluğunu değiştirerek tempo verme · monotonous page
- **contact shadow** · the thin dark shadow where an object touches a surface · tr: nesnenin yüzeye değdiği yerdeki ince koyu gölge · objects float
- **drop shadow** · a soft offset shadow behind an object · tr: nesnenin arkasına düşen yumuşak, kaymış gölge · looks drawn on
- **stock imagery** · generic licensed photos or illustrations · tr: hazır lisanslı fotoğraf ya da çizim · looks generic
- **tabular figures** · digits that all take the same width (CSS `tabular-nums`) · tr: her rakamın eşit genişlikte olması · timers and counters shake
- **optical centering** · centering by eye instead of by exact measure · tr: ölçüyle değil gözle ortalama · play icon looks shifted
- **concentric corners** · inner corner radius = outer radius minus the gap between them · tr: iç köşe yarıçapının dıştakinden aradaki boşluk kadar küçük olması · nested boxes look mismatched
- **scrim** · a see-through dark layer between a photo and its text · tr: fotoğrafla yazı arasına konan yarı saydam koyu katman · text unreadable on a photo
- **baseline alignment** · sitting text of different sizes on the same line · tr: farklı boydaki yazıları aynı alt çizgiye oturtma · price and unit look uneven
- **proximity** · related things close together, unrelated things apart · tr: ilgili öğeleri yakın, ilgisizleri uzak koyma · unclear what belongs to what
- **balanced heading** · heading lines broken to similar lengths (CSS `text-wrap: balance`) · tr: başlık satırlarını yakın uzunlukta bölme · one word alone on the last line
- **surface elevation** · showing height by tone: in dark mode, higher surfaces are lighter · tr: yüksekliği tonla gösterme: koyu modda üstteki yüzey daha açık · popup blends into the page

## Opinionated: patterns often read as generic or AI-made

These are taste calls, not standard vocabulary. Offer them as one view.

- **template look** · the layout every site builder produces: centered hero, three equal cards · tr: site kurucuların ürettiği hazır şablon düzeni · looks generic
- **boxed information** · splitting all content into cards, cells, tables or grids · tr: bütün içeriği kart ve kutulara bölme · looks generic
- **cell grid** · a layout of equal boxes divided by thin lines · tr: ince çizgilerle bölünmüş eşit kutular düzeni · looks templated
- **obvious palette** · the first colors anyone would pick for the topic · tr: konunun ilk akla gelen renkleri · looks generic
- **default gradient** · the purple-to-blue gradient common in generated pages · tr: hazır mordan maviye renk geçişi · looks generic
- **italic emphasis** · one word of a heading set in italics for drama · tr: başlıkta tek kelimeyi italikle öne çıkarma · familiar pattern
- **condensed caps** · narrow, all-uppercase type · tr: dar, hepsi büyük harfli yazı · a stock "bold" look
