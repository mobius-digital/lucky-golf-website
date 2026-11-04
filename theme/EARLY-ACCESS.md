# Black Friday early access page

URL: https://www.luckygolf.com/pages/early-access (page id 142307197205, template `early-access`, published, hidden from the sitemap via `seo.hidden`, noindex via `layout/theme.liquid`). Only Rebel's emails link to it.

Theme: **Lucky v6.3 (BF early access page)**, id 172049662229. It's a copy of live v6.2 (172049465621) made Nov 4, plus these files:

- `sections/lg-early-access.liquid` (the page and its clock)
- `assets/lg-early-access.css` (layout only. The look comes from `lg-bfcm.css`)
- `assets/lg-ea-*.webp` (hero + six tile photos, made from the Black Friday page's JPGs)
- `templates/page.early-access.json` (the six deal tiles)
- `layout/theme.liquid` (one line: noindex for the early-access template)

Until v6.3 is published, the live URL shows a blank page, because the live theme has no `early-access` template.

## What it shows (Central time, by the visitor's clock)

| When | Stage | What's on the page |
|---|---|---|
| until Nov 24 12:00am | soon | "You're early. Nov 24", countdown, How it works. No prices. Sign-ups go through the Alia pop-up |
| Nov 24 to 25 | early | "You're in early.", countdown to Nov 26, six deal tiles |
| Nov 26 to 30 | all | "Black Friday is on.", countdown to the end, same tiles |
| from Dec 1 | over | "That's a wrap.", Shop clubs |

Preview on the unpublished theme: add `&ea=soon`, `&ea=early`, `&ea=all` or `&ea=over`. It sticks for the tab, and `&ea=live` goes back to the clock. Dates and every line are in Customize > the page > Early access.

The page only displays offers and links to them. The money comes from the Shopify discounts and the price changes already scheduled for Nov 24.

## Alia setup (in Alia's app, Cole)

The theme can't create Alia pop-ups. Right now the site-wide "Early bird is on" pop-up also opens on this page.

1. Shopify admin > Apps > Alia > create a new email pop-up. Name it "BF Early Access".
2. Copy: heading "Black Friday, two days early." Line: "Drop your email and we'll let you in Nov 24, two days before everyone else." Button: "I'm in". Thank-you: "You're in. Watch your inbox Nov 24." No discount code.
3. Send sign-ups to the Klaviyo list Nik wants for the early access emails. Ask him which list.
4. Targeting: only on pages where the URL contains `/pages/early-access`. Trigger: on page load.
5. End date: Nov 24 12:00am CT, so it stops when the page opens.
6. Open the "Early bird is on" pop-up (and any other live one) and exclude `/pages/early-access`.
7. Copy the new pop-up's campaign ID. Go to Online Store > Themes > v6.3 > Customize, open the Early access page, and paste it into "Alia campaign ID". That turns on the "Get early access" button, which reopens the pop-up through `window.alia.open(id)`.
8. Open the preview with `&ea=soon`, tap the button and check that the pop-up opens.

Menu names in Alia may differ a little from these steps.
