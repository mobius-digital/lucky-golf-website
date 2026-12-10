# Fit Your Foursome: how entries are stored and counted

Page: /pages/giveaway (template `page.giveaway`, sections `lg-giveaway` + `lg-giveaway-rules`). The official rules are the page's own body text (Online Store > Pages > Fit Your Foursome Giveaway); the source is `rules.html` in this folder.

## What one entry writes to Klaviyo
- Subscribed to list **REM - Nov Giveaway (WgdRYU)**, source "Fit Your Foursome". Email is always subscribed. The phone is subscribed to SMS only if the text opt-in works; if it fails, the entry still goes through as email only.
- Profile properties:
  - `gw_code`: their own 8-character buddy code. It's built from their email, so the same person always gets the same code.
  - `gw_ref`: the code of the buddy whose link they used, if any.
  - `gw_sms`: true if the text opt-in went through.
  - `gw_entered`: when they entered.
- Event **Giveaway Entered**, carrying the same properties. Use it to trigger the welcome flow.
- Video bonus (added Oct 15): after entering, a person can paste one Instagram or TikTok post link. It is stored on their profile as `gw_post` (with `gw_post_at`) and tracked as the event **Giveaway Post Submitted**. Pasting again replaces the link.

## Counting entries at the draw (Nov 17)
1. Export the WgdRYU list with email, phone, SMS consent, `gw_code` and `gw_ref`.
2. Drop anyone ineligible: obvious fakes, throwaway domains, test addresses.
3. For each person, add up their entries:
   - 1 for entering
   - 2 if they're SMS-subscribed
   - 3 for each *eligible* profile whose `gw_ref` equals their `gw_code`. Count each distinct email once, and ignore self-referrals.
   - 5 if their `gw_post` link passes the check below (once per person).
4. Check every `gw_post` link (export the property, or filter the "Giveaway Post Submitted" event) before counting: the post is public, on Instagram or TikTok, posted Oct 14 to Nov 16, shows their current clubs, tags @luckygolfofficial, and has #FitYourFoursome and #sweepstakes. If it fails, no bonus; their other entries stand. Keep a list of which links passed.
5. Expand to one row per entry, pick a random row, and record the seed or method you used.

Bonus amounts are theme settings on the giveaway section ("Bonus entries for a phone number" / "per buddy" / "for a video post"). If they change, change the rules page to match.

## Not handled on the page
- Klaviyo's site-wide 15% off pop-up also shows on this page, covering the entry card on phones. Exclude /pages/giveaway in the form's targeting.
- The welcome flow and confirmation email belong to Nick.

## Change on Oct 15-16, 2026: the video is the only bonus (Cole)
- Theme "Lucky v5.0 (giveaway: video bonus only)" 171788927253 sets phone bonus 0, buddy bonus 0, video bonus 1. The buddy link box and the "2 more entries" phone note are hidden. Rules page updated live Oct 15 (section 4: "Bonus entry" + "Earlier bonus entries").
- CUTOVER = 2026-10-15 23:49:16 UTC = 5:49 pm Mountain (MDT), when Cole published v5.0 (theme updatedAt). Live page checked after: new steps, new FAQ, rules section 4, no old bonus wording.
- Counting at the draw:
  - Before the cutover: phone +2, each buddy who entered with their link +3, and a video post (#FitYourFoursome + #sweepstakes) +5. Honor these.
  - After the cutover: no phone or buddy bonus. A video post submitted after the cutover is +1 and must show their current clubs, say why they need replacing, tag @luckygolfofficial, use #luckygolfgiveaway, and they must follow @luckygolfofficial.
  - Use `gw_post_at` and `gw_entered` against the cutover time to decide which rule applies. One video bonus per person either way.
