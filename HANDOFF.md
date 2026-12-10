# Lucky Golf — Phase 1 handoff

**Short handoff.** The full build log is in `HANDOFF-HISTORY.md` (not auto-loaded). Grep it for the area
you are touching and read only that section. Below are the two most recent sections, which describe the
current state. Add new sections here and move older ones to HANDOFF-HISTORY.md when this file passes 200 lines.

## 37. Copy pass, chat two: the Carver Black, then the putters (2026-08-19)

Cole's order from FINISH-LINE: the Carver 01 Black first (it inherited every
template change from the Gold and none of the per-product copy), then the
putters. Layouts locked. Build guards held on every step (`--check`,
`--links` 60/58/2 declared and zero dead, `test-variants.js`).

### 37a. The Carver 01 Black

The template changes landed on this page on 2026-08-17; the copy underneath
them was still the copy written before the wedge line collapsed into the 01.
**Three claims on the page were stale rather than merely off-register:**

1. It called itself **"the LGW02"** four times, in the buy body, the
   description and the bullets. The site calls it the Carver 01 Black
   everywhere else, and LGW02 is a Shopify tier name, not a product name.
2. *"It is the full six-loft lineup, unlike the gold V2, which stops at
   three."* The merged 01 Gold has six lofts. The sentence argued a
   difference that no longer exists.
3. The close **typed the price into editorial** ("The Black is $109 in every
   loft"). Price is per variant, from products.json, and the standing rule is
   that catalogue facts are never retyped in the copy layer.

A fourth, smaller: `helpLoft`'s sub said the Black's six lofts made "a full
ladder available in this finish", which was written when the gold stopped at
three.

**Description**, now Takomo's shape exactly as the Gold's:

| | was | now |
|---|---|---|
| Headline | "Same club. Quieter about it." | "All the spin, none of the shine. Rip it back and say nothing." |
| Intro | four paragraphs, two of them stale | ONE paragraph |
| Grind | a whole standalone section, one card | one `clubGrinds` sub-block |
| Bullets | Type / Feel / Face / Finish / Hand / For who | Type / Characteristics / Design / Hand / For who / HCP range |

The **standalone `grinds` section is deleted**, the same move the Gold made:
a full-width section with one card in it, on a club built in one grind, was a
screen of scroll saying what four lines say. Its one genuinely useful
sentence, that the S grind lives on the Gold, moved into the K sub-block.
`pdp.js` already sends the buy box's "Which grind?" link to `#club`, so
nothing pointed at the section that went.

The Black keeps a **Hand** bullet the Gold does not have ("Right hand today.
Left hand is coming."), because on this club it is the question a shopper
actually arrives with.

**Specs are three cards**, Clubs / Shafts / Grips, matching the Gold. The old
shape was Club / By loft / Shaft & grip and carried two things that had to go:
a **Price row** in the by-loft matrix, and a **K-versus-S aside on a club that
is only built in K**. Bounce is Takomo's suffix notation with our letter
(`8K`), so the sheet speaks the picker's language (`50K`, `52K`). Every figure
is the Product Reference Guide's LGW01 table, which is what v1.8's platform
note says the Black's numbers are. Nothing the guide does not publish is on
the page.

The reel headline picked up the foil the Gold's has (`.foil.on-dark`, on the
ink band, which is the legal field for it). The look section gained the
mirror of the Gold's cross-sell line: the Gold points at the Black for quiet,
the Black now points at the Gold for light.

**`four` was corrected rather than deleted.** It stopped rendering when the
construction chips came out of the buy box (§36c), but it carried two of the
stale LGW02 references, and dead copy that is also wrong is a trap for
whoever turns the block back on.

**The Black still has no pull quote, and that is correct, not a gap.** It has
**zero reviews** — no rating in products.json, no pull in `_src/data/reviews/`.
The buy-box quote slot renders only on `pullQuote`, so it is absent. Putting a
Gold review there, even labelled as the Gold's, is social proof for a product
that has none. Flagged for Cole rather than filled.

Verified at 1440 and 390: `documentElement.scrollWidth` 1425 and 390, the
spec matrix scrolling inside its own wrap at 390 (640 in a 346 box) exactly
as the Gold's does, three tabs rendering, one grind block, no `#grinds`
section, zero em dashes and zero banned claims in visible text.

### 37b. Cole's three rulings on the Black

**Borrow a quote, and the Black is technically new, and left hand is coming.**
The second and third needed no change: the "New" chip on the Gold's rail and
the left-hand line in the bullets were already on the page and stay.

The pull quote is **verbatim from the lgw01-gold Judge.me pull, with the Gold
named in the attribution** ("Ray O. · Verified buyer · Carver 01 Gold"), so
nobody reads it as proof of a product that has none. Ray O.'s own title and
Ray O.'s own words, one review.

**Two constraints picked him over stronger candidates.** The reviews with the
best feel-and-spin bodies are either untitled or titled after the gold finish,
and a quote praising the shine, on the page whose argument is no shine, fights
the page. The card's markup also hard-codes five stars, so a curated quote has
to be a five.

**Worth knowing for the rest of the pass:** the Gold's own pull quote pairs
`1981 C.o.M.`'s title ("As Good As Gold") with Paul F.'s body. Two reviews in
one card. Not fabricated, but not one person either.

### 37c. The putters: what the copy said that no document does

The two putter pages got the same treatment as the Black (Takomo description,
three spec cards, no typed prices, no internal document names in customer text)
and turned up more than the wedge did.

**Provably wrong, and fixed:**

| | Where | |
|---|---|---|
| *"It is **cast** 431 stainless at 385 grams"* | Blade description | Three lines under its own bullet saying 100% CNC-milled, and against the guide. |
| **"Forged"** as a close-CTA trust chip | `_family-putter.json` | The putters are milled from a single block. Nothing about them is forged. It only ever rendered on the **Blade** — the Mallet overrides `closeTrust` with its own list, which is how a wrong word survived on a shared file. |
| *"The Blade is $199"*, *"The Tracer Mallet is $229"* | both closes | Price is per variant, from products.json, never retyped in editorial. |
| *"from the Product Reference Guide v1.8"* | both spec subs | An internal document and its version number, in customer-facing text. |
| "What **58** golfers said" | Mallet reviews | §36b: never a precise SMALL review count. The widget still prints "Based on 58 reviews" under the score. The Blade now carries its 147, the Gold keeps 551. |

**UNSOURCED, AND LEFT ON THE PAGE FOR COLE.** Three claims are load-bearing on
both putter pages and appear in **no** reference document:

1. **"Slight toe hang (plumber neck)."** HANDOFF §15 recorded this as a
   correction *from the guide*, replacing Shopify's "face-balanced". **The
   guide does not contain the words "toe hang", "plumber" or "neck".** The
   correction swapped one unsourced claim for another.
2. **"Perimeter weighting."** Not in the guide. Spec-to-Benefit gets close
   without the phrase: the mallet "achieves stability through geometry (higher
   MOI from mass distribution) rather than raw weight".
3. **"Deep precision-milled face"** and **"reduces skid, starts the roll
   sooner."** The guide's only face line for a putter is *Construction: fully
   CNC-milled from a single block*. §15 also attributed "deep
   precision-milled face" to the guide; it is not there.

**What was done about each:** (3) is a *performance* claim with a better,
sourced substitute in the same slot, so it is replaced — the pages now say the
face is milled from the same block as the head (true by construction) and take
the feel argument from Spec-to-Benefit (muted, solid, no ring, honest feedback
without harshness). (1) and (2) are *construction* facts, plausible, and Cole
would simply know — so they stay, flagged, rather than being stripped out of
the buy box and the blade-or-mallet module on a documentation gap.

One customer, C.G., describes "the dimples on the face for gripping the ball",
which is evidence the face is textured but is not a source we can write from.

**Structural:** both putters now use `clubGrinds` for the two labelled
sub-blocks between the intro and the bullets. The key was named for wedges but
the markup is generic, and a putter has the same need for two beats that decide
the purchase: the head and the grip on the Blade, the neck and the grip on the
Mallet. **No template change** beyond the comment, which used to say putters
render nothing there.

The Blade also gained the two review modules it was the only club missing: a
buy-box pull quote (Michael M., "Golden blade") and a signature quote (Jay S.,
a contiguous excerpt, not a splice).

Verified at 1440 and 390 on both: `scrollWidth` 1425 and 390, the spec matrix
scrolling inside its own box at 390, three tabs, one intro paragraph, two
sub-blocks, and zero em dashes, zero "cast", zero "forged", zero "premium",
zero "skid", zero version numbers and zero typed prices in visible text.

### 37d. Cole on the spec block, four notes

All four landed on the specs section, and one of them was the template's.

1. **"One loft, one length, one hand"** as the Blade's spec headline: *"bad
   headline, it's a putter, just make it more simple like Takomo."* It was
   being clever about the fact that a putter has one configuration. Now
   **"The Blade, in numbers"** and **"The Mallet, in numbers"**.
2. **"There is one way to buy a Blade, and this is its whole sheet. The
   manufacturer's figures, in full."** *"Sounds terrible and too technical."*
   Now one short line on both: **"Head, shaft and grip. Straight off the
   manufacturer's sheet."**
3. **The Blade's Clubs aside** repeated the headline back and then volunteered
   that a customer had asked for a left hand and could not have one, on the
   page where you buy it. **Deleted.** Nothing in that matrix needs explaining,
   so nothing explains it. The Grips aside (75 g against the mallet's 63 g)
   stays, because it answers a question the number raises. So does the
   Mallet's 35&Prime; height aside.
4. **The spec footnote in `page-club.html`** — *"Rows marked 'needs spec' are
   not published anywhere we can verify. They are left visibly empty rather
   than guessed at."* — rendered on **all five club pages**, and **not one club
   has a needs-spec row**. Every `tbd` in the repo is in gear or a
   discontinued product, and gear has its own template. It was explaining an
   absence, in the voice of the people who built the site rather than the
   brand's. **Removed.** The honesty rule behind it is unchanged and lives in
   HANDOFF, which is where a rule belongs; the chip is self-describing if a
   club ever carries one.

Measured after the removal: the specs band's bottom gap is its own padding and
nothing else, 95px at 1440 and 64px at 390, on the Gold, the Black, the Blade,
the Mallet and the Stryker.


### 37e. The audit, and the rule (2026-08-19)

Cole, after the spec-block notes: *"are you actually reading our guides... the
copy on all of this stuff is really bad... we're trying too hard... I'm the
owner and I'm getting confused looking at this product page."* He asked for an
honest read of every page against Takomo, and an honest answer on whether the
visuals are too much.

**The audit.** Visible copy was extracted from all 58 built pages and read as
copy. Three Takomo PDPs in `_ref/` (201T iron, glove, Blade Polo) were read
end to end. Findings:

1. **§36c mis-described Takomo.** It recorded "a two-beat playful headline in
   Culture-doc vocabulary" as Takomo's shape. Takomo's headlines *describe*.
   The wrong model was written down on the 17th and every page after matched
   it. **But Cole does NOT want Takomo's tone:** "Forged feel meets filthy
   spin. Rip it back and go tap it in" is, by his standard, good. Bold, golf
   vocabulary, a golfer gets it instantly.
2. **The fluff is the body, not the headline.** Three kinds, site-wide:
   *circling* (the Mallet spent 50 words before naming the club); *the page
   talking about itself* ("Every one of these is checkable. That is the only
   reason they are on the page", "Nothing on this page is a rating we
   invented", "Live site swaps this block for the Judge.me widget" on 31
   pages, the needs-spec footnote); and *one writer's tics* ("...and that is
   more or less the point", "...which is exactly why", 48 × "which is",
   the identical "Everyone else is carrying the same club with someone else's
   name on it" aside on all five club pages, the brand line 202 times).
3. **Facts still wrong on the read:** Stryker close said "in a run of a
   hundred" (§15a said removed); Stryker spec sub cited "v1.8"; Our Story says
   10,000+ orders vs the homepage's 30,000+; Our Story headlines "884"; the
   Ambassador page says clubs are never commissioned five times after Cole
   called the homepage's version "stupid"; Putters collection has "Bag the
   blade" on a sold-out blade; Wedges collection carries a full 01-vs-02
   comparison for a club with no price, lofts or date.
4. **Stryker copy carried two unsourced performance claims**: "high launch,
   mid spin, neutral flight" and a "stabilised impact frame... tighter
   dispersion." In no guide, and Shopify's description is empty. Replaced with
   what Spec-to-Benefit actually says (easy launch from titanium; Flex Channel
   recovers ball speed on toe/heel strikes; Glide Sole for consistent contact).

**The rule Cole approved** ("perfect, you nailed it"): **bold, in Lucky's
vocabulary, AND one thing per line, said once, no commentary.** If a golfer
reads it at scroll pace and gets it, it stays. If they'd have to re-read, it
goes. Takomo's virtue is not a tone; it is that the reader never has to work.
Take that; keep the gold, the bold, the culture references. The model is the
Gold's intro paragraph after this date (47 words, the club named in the first
line, facts paired with what they deliver).

**What changed, five club pages:** every intro paragraph (one para, ~45-60
words); the Black's headline second beat (no longer the Gold's "Rip it back",
range across the set); the Blade's headline ("Roll it pure", the locked putter
CTA); every look-section paragraph and **five different asides** (Gold keeps
the original; Black "Gold where it counts, and nowhere else"; Blade "Roll it
pure"; Mallet "Eighteen greens a round, and every one of them sees it";
Stryker "Fill the gap"); five different closes; the Stryker's spec block to
three cards matching the others, plus its first pull quote (John L.L.) and
signature quote (LB06, whose review says what the what-it-replaces module
says). The `.jm-foot` build note and the Black's "not in this mock yet" empty
state came off the templates (club, apparel, reviews).

**The visual answer, measured.** Takomo's iron PDP: white → grey → white →
white → grey → white → footer. Two fields, no texture, six sections. Our Gold
PDP: white → green (animated marquee) → cream → white → ink → white → cream →
green (look) → cream (pull) → white → white → cream → ink (close) → footer.
Four fields plus groove textures and watermarks, twelve sections plus a sticky
bar. On one club page the sixty-day claim appears 12 times, "ships in 1–2"
7 times, the brand line 6, a review-quote moment 3 times, a trust row 3 times,
an Add-to-cart 3 times, a cross-sell rail twice. **Recommendation given to
Cole, not acted on:** thin the club PDP toward six sections (fold, others
also viewed, description, reel, specs, reviews; keep the loft helper on wedges
and Complete your kit below reviews), brand field once per page where it earns
it, each trust claim once. **His call; layouts are locked until he says.**

**Asked of Cole:** captures of Takomo's homepage, one collection page and the
Skyforger wedge PDP, the way the three in `_ref/` were captured, before the
homepage and collection passes.

### 37f. The person, not the pattern (2026-08-19, same day, third pass on the five)

Cole, after reading the second pass: *"I'm not looking at patterns... when you
read Takomo and it just flows off the tongue and a golfer instantly understands
it... do you still feel that? The wedge one maybe. Everything else no."*

He was right, and the reason is worth writing down because it will recur.
**§37e's rule was correct and the shape chosen to satisfy it was wrong.** "Four
short sentences, spec then payoff" produces verbless fragments: *"A forged
wedge with serious spin, for every shot inside a hundred yards. 1020 carbon
steel for buttery feel and honest feedback."* Read aloud, nobody talks like
that; v7.3 calls it "a brochure that got cut up to look edgy". Takomo's bodies,
read live on the Skyforger 002, 101 MKII, 101U and Ignis D2 pages, are
**sentences a person would say**: *"This wedge features full-face grooves for
maximum versatility, a new micro-groove pattern for consistency, and a painted
bottom groove for easier alignment."* Subject, verb, talking to you, every
feature arriving with its *for*, a bit goofy, zero strain.

**Cole's words, which are now the standard:** *"The tone of Lucky Golf isn't a
pattern or something we should structure. It's a person that embodies who we
are and then just talks."* The test for every sentence: would that person say
it to a golfer at the counter.

Two notes on the draft he approved, both applied site-wide from here:

1. **Never "milled from one block of X" / "from a single block".** Cole:
   "comes off tacky." Spec-to-Benefit already said not to *lead* with it; Cole
   does not want it at all. It is "CNC-milled 431 stainless" now.
2. **Never open "The X is a…".** Salesy. Takomo goes straight in. The headline
   and the H1 already name the club.

The five intros as they stand are in the copy files. The Takomo wedge headline
shape ("Killer tech meets versatility. Make 'em spin and get some tap-ins") is
what the Gold's headline copies, which is why Cole liked it; Takomo's other
headlines range from descriptive ("Make the difficult shots feel easier") to
goofy ("Fairway finders never looked so good. Tour-approved.").

### 37g. The rest of each club page, the same way (2026-08-19)

After the intros (§37f) Cole: *"now do the rest of each club page the same
way."* Buy-box body, the labelled sub-blocks, the bullets, the spec headline
and sub, the look section, the helper module and the close, on all five, each
written as the person and each opening through a different door from the
other four.

**The check that now runs before every batch:** the first clause of each
module, five clubs side by side. If two match, it has been templated, whatever
it was called. This batch caught two (the Blade's buy body and spec headline
both opened "Heavy"; the Gold's and Mallet's closes both opened "Pick a") and
they were changed before the build.

What went: buy bodies no longer all end "sixty days to decide" (the trust row
under the button says it); closes no longer all end "Sixty days to decide"
(the close trust row says it); the Gold's For-who bullet was Takomo's sentence
with the nouns swapped ("Any golfer. Whether you're a green-side wizard or
need maximum forgiveness, the SF has your back" → ours had "flop it over
bunkers"); the putters' sub-blocks and the Blade's look paragraphs duplicated
their new intros; the three putter-and-hybrid spec subs were one sentence
three times; the blade-or-mallet module opened "This is the only question
worth asking about a putter"; the Stryker's what-it-replaces sub said what its
intro now says. The kit section's "because they do" is trimmed.

The sixty-day claim still appears ten times per club page after this; the rest
is structural (the marquee runs its list four times, two trust rows, the
modal) and is the §37e visual question, Cole's.

### 37h. Two rulings on the club pages, and a spec claim that contradicted its own table

Cole, reviewing §37g:

1. **Never say the Blade is heavy.** *"Makes it sound bad."* The fact is
   unchanged (385 g against the mallet's 365, both on the sheet) but it is
   written as what it does now. Spec-to-Benefit's own words for that fact are
   the replacement vocabulary: *stability through the stroke*, *resists face
   manipulation*, *planted and deliberate*. Six places changed: the Blade's buy
   body, intro, the head sub-block, the grips aside, the look paragraph, the
   blade-or-mallet module on BOTH putter pages, the putters collection lede and
   its comparison note, and the homepage club-finder card.
2. **Never say the wedge weighs the same at every loft.** Off the Gold's spec
   headline and sub, off the Black's spec sub, off the wedges collection lede,
   and the comparison's `Weighting: 300 g at every loft` row is deleted — it sat
   opposite the 02's *"Progressive through the lofts"*, which made a spec the 01
   shares with nobody read as the thing it lacks. **The 300 g row stays in the
   spec matrix**: that is the manufacturer's sheet and the table is data, not
   copy. Nothing is built on it.

**Found while doing it:** the Gold's Design bullet ended *"Weighting shifts by
loft."* It is in no reference document, and it **contradicted the spec matrix
directly underneath it**, which shows 300 g at all six. Removed.

**Also:** the Carver's cross-sell hook was one sentence on eight pages
(*"Six lofts, and they all feel like the same club"*) and that sentence was
also the banned same-weight claim. Eight different hooks now. And *"Everything
the Gold does"* was opening the Black's buy body, the Black's close and the
Black's hook on the Gold's page; once is the argument, three times is a tic.

**The check now runs two ways** before any batch ships: first clause of each
module across the five clubs (zero collisions), and repeated openings within a
single page.

### 37i. The mallet cover, and the homepage (2026-08-19)

**The mallet cover** got the Blade's ruling: it was selling a $30 cover by
calling our own $229 putter *"the worst-shaped thing in your bag"*, *"wide and
awkward"* and *"wide, flat and heavy"*. The cover's case does not need the
putter to be bad. It is the head everyone sees, and the head a cart dings.

**The homepage**, ten edits, every one either a tic, a duplicate of a club
page, or a claim that had gone stale:

| Was | Why |
|---|---|
| Hero: *"Big-brand performance, an honest price, and sixty days to prove it."* | Three fragments, no verb. Now one sentence. **First draft of the replacement said "three times as much" and that was corrected before commit**: a $99 wedge against a big-brand $180–200 is about double, not triple. The line makes the standard-and-price argument without a multiplier to defend. |
| Gold tile: *"...they all feel like the same club."* | The same-weight claim Cole banned in §37h, still live on the homepage. |
| Blade band: *"...Line it up, let it go, walk it in."* | Four Culture-doc phrases in one paragraph. Now two. |
| Why: *"Here's the thing:"* | Throat-clearing. |
| *"Unrivaled value"* | Superlative. Now "Priced like we mean it". |
| *"Problem? We got you covered."* | Stock phrase. Now "Not the one? Send it back." |
| *"the quiet satisfaction of knowing"* | Writerly. |
| The finish band | Was **near word-for-word the Gold PDP's look section**, and carried the "more or less the point" tic. Rewritten from a different door. |
| *"If that isn't you..."* | The Gold PDP look's exact opener. |
| Highlight tile: *"Nineteen degrees of titanium for the shots your long irons keep missing."* | **The Stryker's buy box with three words changed.** |

Two club-finder cards also collided: the Black's repeated the Gold PDP's
cross-sell hook, the Blade's repeated its own buy box. And *"sits planted
behind the ball"* was on three pages; it belongs to the Blade PDP alone now.

Checked after: the five family-tile hooks, five finder lines and three
highlight lines each have five/five/three distinct openings. Zero em dashes.
Marquee set measures 3,484px at a 390 viewport, so the loop-gap trap (§36b) is
still clear.

**Still Cole's, unchanged:** "Sold direct" three times on the homepage
(§36f.1); the review rail still carries the Vokey/Cleveland and Odyssey quotes
(§26d.2); and the clubs collection lede says the big names *"charge triple"*,
which has the multiplier problem the hero just avoided.

### 37j. The collections (2026-08-19)

Two jobs: stop the collections repeating the club pages rewritten the same day,
and stop the pages narrating themselves.

**Collisions, all created by earlier passes today:**

| Collection said | Where it already was |
|---|---|
| Wedges lede: *"The clubs you use most and think about least."* | **The Tracer Mallet's headline**, word for word, on the club the sentence is actually true of. Wedges lede rewritten. |
| Hybrid lede: *"easier to hit than the iron it replaces"* | The Stryker's what-it-replaces module AND the homepage highlight tile. |
| Hybrid fitting: *"a club at the top of your bag you reach for and then put back"* | **The Stryker PDP's new intro**, near word for word. |
| Clubs story: *"The finish is the first thing anyone mentions"* | The homepage's new finish band, written an hour earlier. |

**The page stops narrating itself**, four places: the comparison footnote
*"Every figure above is from the manufacturer spec sheet. Nothing on this page
is a rating we invented"* (in `page-clp.html`, so it rendered on every
collection with a comparison); *"written down here rather than three clicks
away, because finding it at the wrong moment is worse than reading it now"*;
*"That is the whole argument"*; and the 02 note's *"When those are real they
will be here and not before."*

**"One block" is off the putters collection** — Cole's §37f ruling. It was a
row headline (*"One block of stainless, each"*), both comparison fact columns
and the comparison sub.

**Caught on the re-check:** the new wedges lede opened *"The scoring clubs"*,
which is that collection's own eyebrow, two lines above it. Fixed before commit.

Seven collection ledes, seven distinct openings. Zero em dashes, zero
self-reference, zero "one block" across all seven built pages.

**Left alone, waiting on Cole:** the clubs lede's *"the big names charge
triple"* (same multiplier problem as the hero, §37i); the full 01-vs-02
comparison section for a club with no price, lofts or date; and *"Bag the
blade"* as a live CTA on a sold-out putter.

### 37k. Cole's answers, and the polo and hat (2026-08-19)

**"If it's in the guide it's true."** It is not in the guide. Exhaustive search
of all four reference documents for `toe hang`, `toe-hang`, `plumber`, `neck`,
`perimeter`, `face-balanced`: **zero hits**. The guide's entire LGP02 entry is
twelve lines (category, head shape, construction, material, loft, length,
finish, shaft, grip, hand, headcover, price) and the manufacturer spec table is
loft / lie / head weight / length. HANDOFF §15 recorded "slight toe hang
(plumber neck)" as a correction *taken from the guide*; that attribution was
wrong. **Left on the page, still flagged, still Cole's.**

**"Would Takomo say this?"** — the *"charge triple"* lede. No. Read live,
Takomo makes **no multiplier claim anywhere on their site**: the homepage says
"GOLF, THE FAIR WAY" and "Tour-proven golf clubs priced accessibly", and the
product pages simply put $99 next to a $649 iron and let it sit.
Spec-to-Benefit says the same ("let the price speak"). The clubs lede now
states the standard without the number: *"The same materials and the same
machining as the big names, without the sponsorships and the middlemen in the
price."*

**"What would Takomo say?"** — *"Sold direct"* ×3. Takomo says it **zero
times**; the mechanism never appears, only the result. Ours keeps it once, in
the Why section, where it IS the argument and where the three claims are
spelled out. The two bare chips are gone: the marquee now reads "Forged
wedges, milled putters" and the close trust row "Ships in 1–2 business days".
Marquee set re-measured at 3,780px against a 1920 viewport, so §36b's
loop-gap trap stays clear.

**Comparison correct, "Bag the blade" fine** — no change, per Cole.

**The polo and the hat.** Both closes typed the price into editorial ($67,
$29). The polo's fit note ended on *"the guide above is worth a look"* and its
piece copy commented on its own spec list (*"matters more in August than it
sounds like it does in a spec list"*). **The hat carried a logic slip**: you
could wear it "for eighteen holes in July and still want it on your head **at
the turn**" — the turn is hole nine, so the sentence undercut its own claim.

**Found on the audit: six close headlines began "Go [verb]."** Go own the
green, Go roll it pure, Go hit it further, Go put one in the bag, Go look like
you mean it, Go put something on your head. The polo and hat are now
"Thirteen prints, one shirt" and "Ten of them, one size". **The four club and
homepage closes still all open "Go" — Cole's, and two of them ("Roll it pure",
and the hybrid's slot where "Fill the gap" belongs) are locked product CTAs
from Culture v2.**

### 37l. The visual audit, and rev B as a switch (2026-08-19)

Cole: *"do whatever you think from a visual perspective... an entire audit...
and don't just change it, I want to see the difference and pick one."* So the
proposal ships as a **preview switch**, not a rewrite.

**The `/design` skill is a generator** (logos, CIP mockups, banners, icons,
slides), not an auditor for an existing site. Its design-system framing — token
layers, type scale, spacing scale, field rhythm — is what the audit uses; the
numbers are measured off the real pages and off Takomo's live SF002 wedge PDP
at the same 1440 viewport.

| Measured at 1440 | Lucky PDP | Lucky home | Takomo PDP |
|---|---|---|---|
| Sections | 15 | 16 | 9 |
| **Field changes** | **11** | **14** | **0** |
| Field colours | 4 | 4 | 1 |
| Distinct font sizes | **32** | — | **14** |

**Takomo sets ONE page field** (`#F8F8F8`) and floats white cards on it. Every
apparent band on their page is a card, not a background change. Ours changes
background eleven times on a product page and fourteen on the homepage. That is
what Cole is feeling when he says he gets lost on his own PDP.

**The type finding is the bigger one and is NOT in rev B.** 32 distinct sizes
render on one club page against Takomo's 14, and their top three (14 / 16 /
24px) carry 84% of all text while our top three carry about 39%. The cause is
`clamp()` declared per-component rather than from a scale: seven separate sizes
land between 13.4px and 15.2px at 1440, close enough to look like sloppiness
rather than hierarchy. Fixing it means a real type scale (7–8 steps) and
rewriting every `font-size` to use it. Separate job, bigger blast radius,
worth doing.

**Also found:** radius has two declared steps (`--r` 6px controls, `--r-card`
14px surfaces) plus 50% for circles, but **2px appears 11 times and 9px once** —
off-scale strays. One typeface confirmed site-wide (Archivo, 1,230 elements,
zero others).

**Rev B, what the switch does:**

| | PDP | Home |
|---|---|---|
| Marquee | hidden (its six claims repeat in the buy-box trust row and again in the close) | **kept** — it is the brand landing and rev B's only green |
| Signature pull quote | hidden (third review moment on one page) | hidden |
| Brand band | — | hidden (a logo and four tag words, and the second green field) |
| Others-also-viewed, Complete-your-kit | cream → white | — |

**Result: PDP 15 sections / 11 field changes → 13 / 6. Home 16 / 14 → 14 / 11.**
Page height drops 522px and 827px. Specs keep their cream, and the look section
keeps its green — the gold argument is the one place the brand field earns a
full band.

**How to switch:** `?rev=a` and `?rev=b` on any page. A pill toggle appears
bottom-centre **only when `?rev=` is in the URL**, so a normal visitor never
sees it. It swaps **in place** — no navigation, no scroll reset (Cole,
2026-08-19). Holding `window.scrollY` would not work, because rev B REMOVES
sections and the same pixel is different content: it anchors instead, finding
the section nearest the top of the viewport, remembering how far into it you
are, and putting that section back at the same offset. Verified: standing on
the specs, A→B moves scrollY 5022→4968 and the specs stay pinned at +0. If the
section you are on is one rev B hides, it walks forward to the next visible
one — standing on the pull quote lands you on Reviews, standing on the marquee
lands you on Others-also-viewed. The whole thing is one guarded block at the bottom of `core.css` and
one IIFE at the bottom of `core.js`; **delete both in one commit** once Cole
picks, or promote rev B by dropping the `[data-rev="b"]` guard.

### 37m. The gear pages, and a price that was never real (2026-08-19)

Thirteen gear pages, audited as a set rather than read one by one. The tone
problems were minor. The pricing was not.

**A fabricated markdown.** `grip-putter-stock`'s chip block read
**"$19.95 / Down from $30."** Every gear variant in `shopify-raw.json` was
checked — grips, gloves, tees, covers — and **not one carries a
`compareAtPrice`**. $30 is a price this grip has never been sold at. That is
the same reason FINISH-LINE §1a killed the Sale collection, except this one was
live on a product page. Removed.

**A price that had gone stale in prose.** `cover-driver` said **"Thirty
dollars"** twice about a cover that costs **$40**. Spelling a price out in
words dodges the no-typed-price rule and then rots silently, because nobody
re-reads prose when a number moves. Both instances gone; the argument works
without it.

**Eleven more typed prices** came out of chip blocks and body copy: five clover
grips ("From $9.95"), two putter grips ("$19.95 to $26.95"), the glove
("$17.95 / Less than the ones in the pro shop" — also a price comparison), the
tees ("$9.95", plus the buy body spelling it out as "nine dollars ninety-five"),
and the mallet cover. Every one is replaced by a real product fact.

**A live inventory count was on the tees page**: *"In stock / 1,257 packs of
them."* Stale the moment one sells, and an internal number besides.

**The last self-referential copy**: the tees' *"not published anywhere we can
verify, so they are marked below rather than guessed at"*, the blade cover's
*"That is the entire job"* and *"Buy one anyway."*

**A violation I introduced and caught in the same pass.** The driver cover's
replacement line read *"this is the cheap insurance."* Spec-to-Benefit bans the
word outright and §26d had already removed it from **this exact page** in July.
Recorded because the lesson is the guard, not the slip: **re-run the banned-claim
sweep after writing, not only before.**

Swept after: **zero** hits for cheap / premium / "Down from" / prices in words /
the inventory count / game-changing / disruptive / affordable luxury /
tour-proven, across every product page, every collection and the homepage.

### 37n. Our Story, the Ambassador page, Reviews and the support cluster (2026-08-19)

The last of the copy pass.

**Our Story carried a number that contradicted the homepage.** Its stats block
said *"more than 10,000 orders. Shopify's count, not an estimate"* while the
homepage says 30,000+ (34,360 verified, §36b). Both were presented as Shopify's
count. Now *"Customers, and more than 30,000 orders behind them."*

**Our Story also had more self-reference than any other page** — it is the page
most tempted to explain its own editorial. Six passages out: *"Every one of
these is checkable. That is the only reason they are on the page"*; *"What is
unusual is publishing it plainly, per loft, in a table you can read before you
buy"*; *"because a sixty-day promise with the catches buried is not really a
sixty-day promise"*; *"That is not a service promise with a number attached.
There isn't one published, and inventing one would be worse than admitting
it"*; *"Verbatim from Judge.me, like every quote on this site. Nothing here is
written by us and attributed to somebody else"*; and the footer note
*"Photography for this page does not exist yet."* Its putters line also still
said "cut from a single block".

**The Reviews page was explaining the site's own curation rule** to customers
(*"The 4-star-and-up rule on this site governs curated pull quotes, not this
widget"*) and naming the repository (*"stored in the repo verbatim. The live
site renders the widget itself"*).

**Two forms said "prototype."** True — neither the ambassador application nor
the contact form sends anywhere — but that is developer language on a customer
page. Now *"This form doesn't send anywhere yet. Email … and it reaches us
today."* The disclosure stays until the forms are wired up: the alternative is
a form that silently eats an application.

**A build guard did its job.** Deleting `moreAside` from three copy files left
`{{moreAside}}` unresolved and **stopped the build**. The fix is the better
one: the slot is now `{{#moreAside}}`-optional in all three templates, so a
page with nothing to say there says nothing — which is how three build notes
came to be rendering to customers in the first place, filling a slot that
demanded filling.

**Sweep of all 58 built pages: zero** self-reference, zero tics, zero banned
claims, zero stale numbers, zero em dashes.

**One orphan, flagged not deleted.** `01-home-uupm-revamp.html` is a July 30
side-by-side experiment: not in the registry, not built by `build.py`, linked
from nowhere — but still **publicly served**, and it carries em dashes, "charge
triple" and "single block". Today's `?rev=a|b` switch supersedes what it was
for. Recommend deleting it; it is Cole's file and git has it either way.

### 37o. The neck, determined from the photographs; and the type scale (2026-08-19)

**Cole: "you look and determine."** Four Shopify studio shots of the LGP02 were
opened at full resolution. Three findings, and the copy now matches all three.

1. **It is NOT a plumber neck.** A plumber neck bends forward, runs
   horizontally, then drops into a short vertical post offset from and parallel
   to the shaft. This club has **one smooth bend where the shaft flows straight
   into the heel: a short slant neck.** The word was wrong on both putter pages,
   and HANDOFF §15 had attributed it to a guide that never contained it.
2. **Toe hang is real.** It is heel-shafted with the shaft axis outside the
   centre of gravity, so the toe hangs and it is **not** face-balanced. The
   direction of the claim was right. **"Slight" is dropped** — how much it hangs
   cannot be read off a photograph (it needs the club balanced on a finger), and
   a slant-neck fang mallet is usually moderate rather than slight.
3. **Perimeter weighting confirmed.** It is a fang mallet: two long rear wings
   carrying mass at the extremes, centre hollowed out. Textbook high-MOI, and
   exactly what Spec-to-Benefit means by "stability through geometry rather than
   raw weight."

**The type scale.** Before: **71 distinct `font-size` declarations across 349
rules**, and **21 of them between .66rem and 1.0625rem** — a 0.4rem span cut
into 21 pieces, which reads as inconsistency rather than hierarchy. Eight
tokens now (`--fs-xs` through `--fs-xl`), **309 of 349 rules on the scale**, 31
left as `clamp()` because they are the display system (`.disp` / `d-xl` …
`d-s`), and 9 genuine one-offs.

| Club PDP at 1440 | Before | After | Takomo |
|---|---|---|---|
| Distinct rendered sizes | 32 | **15** | 14 |
| Top three carry | 39% | **66%** | 84% |
| Body/UI sizes | ~21 | **6** | — |

Every move was under 1px, and it shows: page height 11,306 → 11,341 (+35px),
nothing reflowed, `scrollWidth` 1425 at 1440 and 390 at 390, and **no text fell
below the 10.6px floor** §36a set when Space Mono came out. Three "close this
overlay" buttons that were 1.15/1.3/1.3rem for no reason are now one size.

`_src` was backed up to the scratchpad before the sweep. The token block in
`core.css` carries the rule: **add a step only if no existing one fits — a new
near-duplicate is how the last twenty-one happened.**

### 37p. Dead pages deleted, and the sweep that found two sub-floor sizes

**Four stale pages deleted** (Cole: *"if it's old we don't need it"*):
`01-home-uupm-revamp.html` (the July 30 side-by-side, superseded by `?rev=a|b`),
`_brand-variants.html`, `_groove-options.html`, `_why-options.html`. None was in
the registry, none was linked from a page — but all four were **publicly served**
and carried copy from before the rulings. Only HANDOFF and DEVELOPER-HANDOFF
mention them, as history, which is where they belong.

**`_src-home-template.html` was KEPT** and is not a page: it is the pre-split
monolith that `tools/split-src.py` reads. Deleting it would remove the
provenance of `_src/`.

**The verification sweep after the type-scale change caught two things a
1440-only sweep would have missed.**

1. `.br-fk-badge` on the Ambassador page rendered at **9.6px**, under the
   **10.6px floor** §36a set when Space Mono came out. It had been under it
   since that pass; the type audit is what surfaced it.
2. `.clp-tag` rendered at **8.8px on phones only** — the value lives inside a
   `max-width` media query, so it is invisible to any desktop measurement. Both
   are on `--fs-xs` now.

**Final state, measured.** Smallest rendered text on every page checked at 390:
**10.9px**. Zero horizontal overflow at 1440 or 390 across home, all five club
pages, all four club collections, apparel, gear, both brand pages, reviews,
returns, FAQ, search and 404. Distinct sizes per page now 11–19 (was up to 32);
`--check` reports all 58 identical; `--links` 60/58/2 and zero dead; variants
pass.

**Lesson worth keeping: sweep at BOTH widths.** A phone-only override is
invisible to a desktop audit, and that is exactly where the worst offender was.

### 37q. The first real photography lands (2026-08-23)

Cole sent a 6.3 GB archive from his DAM: **526 files**, and it changes the
photography position materially.

**What is in it.** Apparel is **studio only** — all 10 hats (10 frames each)
and 13 polos (6 each), ghost-mannequin on white up to 6718×6718. It looks like
the same studio work already on the Shopify product pages, and **every one of
SHOT-LIST's 23 apparel briefs asks for ON BODY**, so it does not close that gap.
Clubs are the find: a real course shoot (Canon `3M6A*` originals at 5464×8192,
plus RAW and HEIC) — a golfer out of a bunker, the blade cover in hand at
golden hour, the 3.0 grip backlit. Plus **61 video clips**, several named
`BROLL`, against 5 empty product-film slots and 36 reel cards.

**How 258 club images got reviewed:** contact sheets. Eleven 6×4 montages with
numbered tiles and a JSON index mapping number → path. Reviewing a shoot one
`Read` at a time is not affordable; eleven sheets is.

**Eight chosen, resized, uploaded, wired in.** 2048px long edge (matching every
existing Shopify image), WebP, **2.4 MB for all eight** against ~165 MB of
originals. Uploaded through `stagedUploadsCreate` → multipart POST → `fileCreate`,
all eight `READY` on the CDN. Slots filled: the five club look sections, both
clubs-collection story rows, and the homepage finish band.

**The photo slot is now conditional.** `{{#photoSrc}}` renders a real `<img>`;
`{{^photoSrc}}` renders the labelled brief exactly as before. **The `photo`
brief stays in every copy file** — it is the record of what the slot asked for,
and it comes back if `photoSrc` is ever removed.

**Two traps worth keeping:**

1. **`height:auto` is load-bearing on `.clp-row-img`.** The `<img>` carries
   width/height attributes to reserve space, and that height is a
   *presentational hint that beats `aspect-ratio`* — the collection rows
   rendered **628×1536 instead of 628×471** until `height:auto` was added.
2. **A lazy image reads as broken in this environment.** `.look-img` reported
   `complete:false, naturalWidth:0` and looked like a failed load. It was
   `loading="lazy"` below the fold, and §36e's frozen-scroll trap means
   `scrollIntoView` does nothing while the pane is hidden. Proving it needs
   `new Image()` or clearing the attribute and re-assigning `src`. Verified
   loaded at 1366×2048 both ways.

Verified: all eight load, zero placeholders left in the filled slots, 4:3 on
the collection rows, no horizontal overflow at 1440 or 390, `--check` all 58
identical.

**Still needed from Cole: the on-body apparel shoot.** 23 briefs, and nothing
in the archive covers them.

### 37r. Video lands: four product films and six reel clips (2026-08-23)

The archive's 61 clips, reviewed the same way as the stills — four numbered
contact sheets built from one extracted frame per clip, with duration,
resolution and size on every tile. `ffmpeg` is not on this machine; `pip install
imageio-ffmpeg` ships a 7.1 binary, which is what made all of this possible.

**The shoot splits cleanly by aspect**, which is what made the assignment
obvious: **1920×1080 at 20–30s** are product films, **1080×1920 at 3–20s** are
vertical social clips, and the 1080×1080 squares are neither. The site wanted
exactly those two shapes.

**Transcoded before upload, and that is the headline number: 1,063 MB of
masters became 52.8 MB.** H.264, 1080p, CRF 24, `+faststart`. A single BROLL
master is 194 MB; the clip on the page is 1.5 MB. Uploading masters to have
Shopify re-encode them would have been the wrong shape.

**Uploaded as `FILE`, not `VIDEO`.** The VIDEO resource creates a Shopify-hosted
`Video` with its own player and a transcode wait; FILE gives a plain `.mp4` CDN
URL that drops straight into `<video><source>`, which is what these templates
use. No processing wait, no player to fight.

| Slot | Filled |
|---|---|
| Product films | Gold 28s · Blade 21s · Mallet 25s · Stryker 25s, each with a real poster frame |
| Reel cards | 3 on the Gold, 3 on the Blade |

**The Black gets nothing, deliberately.** There is no Shadow Black footage in
the archive, and a gold wedge clip on the Black's page would be a lie. Its
briefs stay.

**Two mechanics worth keeping.** The film uses `poster` + `preload="none"`; the
reel cards use **`preload="metadata"` with no poster**, so the browser pulls
just enough to paint a first frame instead of showing six black boxes — six
posters for six cards was not worth the upload. And the Blade **had no `reel`
array of its own**, inheriting the putter family's; it has one now, because
three of its cards carry Blade footage and the Mallet's must not.

Verified in-browser: every film `readyState` 4, correct duration, 16:9 at
644×362, reels 1080×1920 and 16s, no horizontal overflow, `--check` all 58
identical.

### 37s. Video pulled, images extended, and Cole was right about the boxes (2026-08-23)

Three instructions.

**1. Every video removed.** Cole will hand-pick clips himself. The conditional
stays in `page-club.html` and `page-club.js`, so dropping `videoSrc` / `reel[].src`
back in is the whole job. The ten files remain in Shopify Files.

**2. "Are you sure the corner radiuses are right? They look off." HE WAS RIGHT,
and on all three slots.** The images were given `--r-card` (14px) as a blanket
value instead of copying the box of the `.ph` each one replaced:

| Slot | The placeholder actually is | Was given |
|---|---|---|
| `.look-ph .ph` | absolute inset:0, **`border-radius:0`** | 14px |
| `.spot .ph` | **`aspect-ratio:4/5`, `--r` (6px)** | 14px, and a LANDSCAPE file in a PORTRAIT slot |
| `.clp-row-ph` | already sets 4:3; its `.ph` is absolute inset:0 | double aspect-ratio |

**The check that should have existed from the start, and does now:** inject a
`.ph` into the image's own parent, read both computed radii, compare. Run
across all 21 images it caught two more — the wide highlight tile (image 6px vs
tile 0px) and the Our Story hero (image 0px vs `.ph` 6px). Final run: **21
images, zero problems.**

**3. Images everywhere.** Fifteen more stills chosen, resized to 2048px, and
uploaded: both rows on the wedges, putters and hybrid collections, the Our
Story hero and two of its three rows, and four homepage slots. `page-brand.html`
gained the same `{{#photoSrc}}` conditional the other templates use.

**Two deliberate substitutions, both recorded in the copy files:** the putters
row 0 brief wants **both** Tracers side by side and no such frame exists, so it
carries the Blade's milled face — which supports the paragraph without
pretending to be the two-club shot. Our Story row 0 reuses the wedge-face macro
already on the clubs collection.

**Still empty, because the photograph does not exist:** the 23 apparel on-body
slots, Our Story's portrait of Cole, the homepage's "hands regripping on a
bench", the homepage's polo and hat on-body tiles, the Ambassador group shot,
the tees flat-lay, and the Carver Black's look section.

---

## §38 — THE VOICE LANDED (2026-08-25)

Our Story was rewritten seven times against Takomo's About page. Cole signed
off: *"Now this is good. You finally found a voice, personality, etc. That is
consistent across this entire page."*

**The root cause of every earlier flat draft was this document's own tone
guide.** `references-how-we-write` v7.1–7.3 banned "us-vs-them defiance" and
named "new dress code" as a non-Lucky line. That paragraph built a careful
person, not Lucky. It is reversed in **v8.0**, and **v8.1** adds the section
**"The approved model"** — the approved lines verbatim, the two legs of the
argument, and the hard rules.

**Read `VOICE-ROLLOUT.md`** for the site-wide re-pass plan and the
comparison-page spec. It is the entry point for the next session.

**Hard rules set this day, site-wide:**
- Never name the founder on a public page. (This removed the January Z. quote
  block from Our Story, since the review names him.)
- Trust claims stay vague: "thousands of happy golfers", "60-day test drives".
  No order counts, no review counts, no "zero tour pros paid".
- No process vocabulary in brand copy. "Forged", "CNC-milled" and alloy numbers
  live on product pages. Brand copy says "the same high-end materials the big
  names use".
- Internal strategy language ("influencer arbitrage") never reaches a page.

**Page structure now:** hero (darkened photo, centred, small headline) →
manifesto (two-tone display left, conviction copy right, staccato close) →
three popup cards (the card IS the button; `<dialog>` carries the copy) →
ink year-rail timeline → keep-looking. Nine bands became five; ~9 screens
became 3.

**New template blocks on `page-brand.html`,** all gated, all reusable on other
pages: `{{#manifesto}}`, `{{#trio}}` + its dialogs, `{{#timeline}}`. The dialog
behaviour is `brDialogs()` in `_src/core.js` and is smoke-guarded.
