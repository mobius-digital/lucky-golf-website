# Fit Your Foursome giveaway ads: restart from scratch (2026-10-14)

Cole rejected all of rounds 1-8. Start over. Nothing from round 8 is approved except, possibly, the idea behind ad 1 (it shows the whole prize). Do not reuse round 8 copy or layouts.

## What Cole said (2026-10-14), in his words as near as possible
- If you're doing a giveaway, you want to SEE the giveaway. Every ad has to show what you win.
- The copy doesn't make sense ("Win your whole group a short game", "If you win, they win", "Four sets, one entry"). He doesn't recognise it as copy he approved.
- The AI images are bad and have cost him money. Stop overcomplicating it.
- Don't tell him he's right. Do the work and get it right.

## Fact to know up front
`COPY-R6.md` is headed "DRAFT, awaiting Cole" and says nothing gets built until he approves it. The R7 handoff called it approved. It wasn't. Treat every line in it as unapproved.

## The order of work (no image spend until steps 1 and 2 are approved)
1. **Copy.** Load the `lucky-golf-copy` skill and read it properly (How We Write v11, prompt-patterns "Ads"). Think as the consumer scrolling a feed: what makes a golfer stop, believe it's real, and enter in 10 seconds? The prize has to be named plainly. Write a short set of headline/sub pairs, plain and clear first, clever only if it's instantly clear. Show Cole the copy as a list and get his yes before anything else.
2. **Research + 5-7 inspirations.** Study the top giveaway ads (Takomo's MEGA GIVEAWAY and TPC Sawgrass, Vice, Bad Birdie, Stix, PXG, Sunday Golf, plus non-golf giveaway winners; Atria and the Meta ad library are connected). Pick 5-7 real reference ads you would actually copy the structure of, show them to Cole with one line each on why they work. He picks.
3. **Build** the picked ones only, with his approved copy. Every ad shows the prize.
4. **Iterate** on what he keeps, then new concepts and formats.

## Prize facts (unchanged)
4 winners: you + 3 buddies you pick. Each gets 3 Carver 02 Gold wedges, 1 Eclipse putter (Mallet or Blade, winner's choice), 1 Stryker hybrid, 2 Classic polos, 2 hats (winner's choice of style). $927 a set, $3,708 total. Free to enter. Ends Nov 16, 11:59 pm MT. Entries: email +1, phone +2, +3 per buddy who enters with your link. No bags in the prize.

## Product truth (approved by Cole 2026-10-14)
`truth/truth-sheet.png` + photos in `truth/`. Carver medallion = green clover on a BLACK disc. Eclipse Mallet has NO clover on top (only on the face, heel end). Stryker: small WHITE clover on the crown. Every logo is L-clover-CKY with the L.

## Images
- Cole's image model is **Astra = `gpt-6-astra` in Codex**, not ChatGPT chat. Run: `codex.exe exec -m gpt-6-astra --skip-git-repo-check -i ref.jpg ... - < prompt.txt` (codex.exe under AppData/Local/OpenAI/Codex/bin/<hash>/). Quote before spending.
- Real photos: Shopify product heroes (truth/), shoot photos (assets/, assets/lib/), Air library.
- Astra kept dropping the L from polo logos and garbling the Stryker sole; check every logo at 100%.
- QA = crop every product at 100% beside the truth photo, write out every difference.

## Tools
Ad builder pattern: `build-r8.py` / `render-gw.py` (renders gw-*.html to out/, checks the 1:1 safe zone x 64-1016, y 135-1215 on 1080x1350). Reuse the plumbing, not the layouts.

## Rules
No em dashes, no exclamation marks, no invented numbers, no competitor names, no price-parity lines, no "full set", no gold type on green/dark. Frame / Locus uploads only after Cole picks. Report as Did / Test / Questions for you, very short.
