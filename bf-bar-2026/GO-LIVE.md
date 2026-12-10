# Black Friday deal bar: go-live, Mon Nov 23 night

Preview theme: Lucky v7.5 (172264259861). Nothing below is done yet. Every step waits on Cole's typed yes.

## What's on v7.5 (built Nov 18)
- Deal band, Takomo-style (snippets/lg-dealbar.liquid + assets/lg-dealbar.js): one black bar with checkpoints at the top of the bag, full width under the header on club pages, the BF page and the early access page, plus a black "Add this club to unlock" box under each club's price. Folds to one line in the bag at 3 clubs.
- Free wedge card at 2 clubs, top of the bag: "Get your free wedge ($100 off at 3 clubs)", one tap (same hand, gold, a loft they don't have). Towel + divot tool cards toward free shipping.
- Images: relit gold/black studio shots for clubs in the bag (shaft runs out of the tile); no bottom fade on BF club cards; polos, hats and accessories on dark cards with one warm tile (assets/lg-bf3.css, end of file).
- Free towel/divot auto-add for club orders removed (assets/lucky-site.js bfJobs). Postcard gifts (mailJobs) untouched.
- Copy: no free towel or divot with clubs on the BF page, club pages, page settings, FAQ.
- Also synced in: the Nov 17 BF page work that was only on live v7.4 (VIP gate, 6pm CT, plus buttons, polo picks).

## When the bar shows (by the clock, nobody flips anything)
- Tue Nov 24 8am CT: VIP only (LUCKYMAIL in the cart, postcard visitors, email links with ?code=LUCKYMAIL, the early access page).
- Thu Nov 26 6pm CT: everyone. Gear prices in the add-ons show 25% off.
- Mon Nov 30 11:59pm CT: off.

## Monday night steps
1. **Re-sync live into v7.5.** Live v7.4 got edited after v7.5 was copied. Pull live and diff these files; copy any newer live edits into v7.5 before publishing:
   sections/lg-bfcm.liquid, sections/lg-early-access.liquid, sections/lg-club-main.liquid, snippets/lg-bf3.liquid, snippets/lg-bf-gc.liquid,
   assets/lg-bf3.js, assets/lg-bf3.css, assets/lg-bfcm.js, assets/lg-bfcm.css, assets/lucky-site.js, config/settings_data.json, templates/page.black-friday.json, templates/page.early-access.json.
   Folder: Website/bf-bar-2026 (v75 = the preview, live = live as of Nov 18).
2. **Take the `bf-gift` tag off 7 products** (Gold, Poker, Splash Ink towels; Gold, Poker divot tools; the 2 unlisted "Lucky Golf Towel" / "Lucky Divot Tool").
   Why: the club ladder function (LUCKYMAIL and the BF automatic discount) makes anything with that tag $0 at 2+ clubs, even when added by hand.
   The postcard gift does NOT need the tag: it runs on the LUCKYMAILTOWEL / LUCKYMAILDIVOT codes, which target the Gold variants directly.
   Do this the same night as the publish. If the tag is off but live v7.4 is still published at Thu 6pm, its old auto-add puts a paid towel + divot in bags labelled "Free gift".
3. **Publish v7.5** (Cole). The black putter launch also needs v7.5 live before Tue 8am.
4. **Phone checks after publish** (test cart, nothing bought):
   - Postcard: open luckygolf.com/?utm_source=postpilot, add a Carver: Gold towel + divot go in at $0 in checkout.
   - VIP: /pages/early-access after 8am Tue, add 2 Carvers: bar says "$50 off ✓ Add a 3rd wedge for $49.", checkout shows $50 off, no free towel.
   - Add a towel by hand with 2 clubs: it charges full price.
   - Tap the 3rd wedge Add: 3 clubs, bar says "$100 off ✓ That's a Carver on us.", checkout $100 off.
5. **Thu Nov 26 6pm CT:** a fresh phone (no code) sees the bar; towel shows $18.75, divot $9.

## Not changed (on purpose)
- No discount or app function was touched. Free shipping stays $145.
- The home page band still says Early Black Friday; the BF page session owns it.

## Test on the preview before then
https://lucky-wedges.myshopify.com/products/lucky-golf-lgw02-gold?preview_theme_id=172264259861&deal=on
`deal=on` forces the bar on (preview only). Until Nov 20 the cart still shows the live Early Black Friday money ($20 / $50), so the bar's numbers and the cart total won't match in preview. Gear in the add-ons shows the BF 25% in preview.

## Nov 20 night audit (Opus)
- Fixed on preview: black Eclipse putters ($249, no-sale) no longer counted as deal clubs (Shopify ladder ignores them); black Carver shown at its real $119 (+$20 as the free pick); BF page early access 8am CT Nov 24 (was midnight); club cards say "3 clubs ship free".
- Checked: 15 phone bags x 4 club pages + bag, desktop BF page / wedge page / bag, every BF page phase (soon, list, live, cm), real checkout with LUCKYMAIL: 2 gold + 1 black = $217, $100 off, matches the bag.
- Shopify: BF ladder scheduled Nov 26 6pm to Nov 30 11:59pm CT; LUCKYMAIL active; price tasks Nov 21 / Nov 24 / Dec 1 scheduled on Cole's PC.
- Still true: bf-gift tag on towels/divots makes a towel FREE with 2 clubs (tested). Remove at publish.
- Shipping mismatch: theme says free from $195, Shopify gives free from $145. Pick one before publish.
