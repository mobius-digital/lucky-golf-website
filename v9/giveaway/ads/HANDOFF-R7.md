# Fit Your Foursome giveaway ads: handoff to a fresh session (2026-10-13)

The previous session failed six rounds. Read all of this before touching anything.

## The job
At least 20 static ads for the Fit Your Foursome giveaway, at Takomo and Vice quality. Format: 4:5 at 1080x1350, with every word inside the 1:1 safe zone (x 64-1016, y 135-1215). No stories.

**The copy is APPROVED.** It's in `COPY-R6.md` (23 ads, by angle, with a format for each). Use those words exactly. Don't add lines.

## The prize (facts)
- 4 winners: you, plus the 3 buddies you pick.
- Each winner gets:
  - 3 Carver 02 Gold wedges
  - 1 Eclipse putter (the **Eclipse Mallet**, LGP02, $229)
  - 1 Stryker hybrid
  - 2 polos
  - 2 hats
- $927 a set, $3,708 in all. Free to enter. Ends Nov 16, 11:59 pm MT.
- Entries: email +1, phone +2, +3 for every buddy who enters with your link.
- Bags are NOT in the prize. Never show a bag as part of it.

## Why the last session failed (don't repeat it)
1. **The quality checks were fake.** I listed features I expected, then "confirmed" them at thumbnail size. Cole caught all of these:
   - A clover on top of the putter. The real Eclipse Mallet doesn't have one.
   - A Stryker that doesn't look like the real one. I never actually compared it.
   - Shapes that were off on every club.
2. **I picked bad reference angles** (side, from below, sole, odd 3/4 views). The AI copies whatever angle you give it, so the clubs came out looking wrong.
3. **The "mega giveaway" didn't show the mega prize.** It had clubs only, no polos or hats. Every mega or prize ad must show the WHOLE set: 3 wedges, putter, hybrid, 2 polos, 2 hats.
4. **The copy was bloated** (rounds 4 and 5). That's fixed: use COPY-R6.md as written.
5. **Fake composites.**
   - Pasting real cutouts into AI scenes looked fake, both the bag in round 4 and the head swaps.
   - Clubs too small in the frame came out as blobs, because a head 50 px wide can't be drawn right.
6. **Wasted credits.** I generated images before the product truth was settled.

## Step 0: the product truth sheet (no credits; Cole confirms it before ANY generation)
- **Pull canonical photos.** For each prize item, use the actual Shopify product images; the Shopify connector can read them. The products are:
  - Carver 02 Gold
  - Eclipse Mallet (LGP02)
  - Stryker (LGH01)
  - Which 2 polos and which 2 hats are in the prize? Ask Cole.
- **Build one sheet.** For each item, show the best hero photo and a written description of exactly what it looks like:
  - shape
  - where the clover is, and where it is NOT
  - finish
  - shaft colour and band
  - grip colour and logo
- **Show it to Cole and get a yes.** That sheet is the only source of truth for every image and every check after it.
- **Text facts** are in `.claude/skills/lucky-golf-copy/references/product-reference-guide.md`. Example: the Stryker has a brushed satin gold face, a polished mirror gold sole, and a gloss black crown with a gold starburst fading to black, with the clover on the crown.

## Step 1: one ad, done right, before any others
Start with ad 1 (Takomo "MEGA GIVEAWAY"). It must show the full prize. Look at Takomo's mega poster in the reference folder: the product is big, and the person stands in the light behind it. Cole liked that look.

## How to check an image (the real check)
- **Crop at 100%.** For each product, crop the AI version at full size and put it beside the canonical photo at the same size and from the same angle.
- **List every difference you can see** (shape, logo placement, an extra or missing clover, colours, proportions), not a pass mark. Any difference in shape or logo is a fail: fix it with a one-line ChatGPT edit, or regenerate.
- **Check at phone size too.** Look at the finished ad next to the Takomo reference at about 400 px wide. Would it hold up in a feed?
- **Show Cole the check sheet with the differences written out**, including the ones you decided were fine.
- **The 1-second test.** Every ad shows within a second:
  - it's a giveaway
  - it's free
  - the value (where the copy calls for it)
  - you + 3 buddies
  - the products

## Tools and paths (main checkout: `C:/Users/wetzl/Lucky Golf/Website/v9/giveaway/ads`, untracked, so use absolute paths from a worktree)
- **Copy:**
  - `COPY-R6.md`: the approved copy
  - `/lucky-golf-copy` skill: run it if any line needs touching (it shouldn't)
- **Build and render:**
  - Builders write `gw-*.html`
  - `python render-gw.py <filter>` renders to `out/` and checks the safe zones
  - Shared pieces: `build-gw.py` (HEAD, LW/LI logos, ENTER button) and `gw.css`
  - Latest builder: `build-r6.py`
- **Images:**
  - Real photos: `assets/` and `assets/lib/`. Hero shots so far are in `ai/hero/`, but re-pick them from Shopify in Step 0.
  - Competitor references: scratchpad `ref/` crops of Takomo, Vice and others. Copies are in the gallery artifact https://claude.ai/artifact/7spmQzJvqgDC7ksm9GtZkw
- **ChatGPT** (Cole's Chrome, via Claude in Chrome):
  - Start a FRESH chat for every scene, so earlier references don't leak in.
  - Upload refs: use `find` on "Attach files", then `file_upload`.
  - Insert the prompt: `document.querySelector('.ProseMirror')` plus `execCommand('insertText')`, then press the Return key.
  - Images come back at 1122x1402. To capture: draw a full-screen overlay `<img>` scaled by `innerWidth/1512`, take full-res screenshots at offsets 0 and 620, then stitch them with the scratchpad `grab.py`. If the overlay isn't scaled, the stitch comes out garbled.
- **Credits:**
  - Quote before spending.
  - Settle the product truth first.
  - Make one scene, check it, show it, and only then do more.

## Standing rules
- **Copy rules:**
  - No em dashes, no exclamation marks, no all-caps for emphasis.
  - No invented numbers, no competitor names, no price-parity lines, no "full set".
  - Gold type never goes on green or dark grounds.
- **Approvals:**
  - Upload to Frame only after Cole approves specific ads.
  - Locus batch 440 only after he picks.
  - Report in three short sections: Did / Test / Questions for you.
