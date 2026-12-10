# Lucky Golf approval preview · revision two

Run from the repository root:

```powershell
node tools/build-approval-preview.cjs
node tools/serve-approval-preview.cjs
```

Open http://127.0.0.1:4173/approval-preview/index.html.

## What to review

- **Home:** V1’s full-width photo hero, five-club lineup, putter feature, value section, working club finder, Lucky brand band, sourced pull quote and reviews, reassurance, course photography, finish feature, ambassador program, apparel and closing section. The original social reel is represented by real brand photography, without fabricated customer posts.
- **Carver:** Gold/Black, hand and available loft/grind options, one-to-three wedge sets, image gallery and enlargement, product detail, specifications, reviews and cross-sells.
- **Polos:** 13 prints, collar and available-size filters, and a size picker for adding to the demonstration bag.

The bag works across all three pages. Quantities and removal update the subtotal. Checkout only displays a confirmation that no order or payment was submitted.

## Design decisions

The later Claude ink-and-gold palette on V1’s homepage structure: white navigation and shopping surfaces, neutral product stages, metallic gold accents, ink brand moments, and green in the Lucky clover and real photography. Archivo keeps its bold condensed display voice; body copy and shopping controls stay conversational and clear. Carver retains the newer gallery-and-configuration arrangement. Mobile product photographs form a compact carousel before the buying controls.

The first approval preview is preserved under `previous/`. All changes remain isolated here. The restored homepage deliberately keeps V1’s long structure for this approval round.

The source is `_src/approval-preview/`. The build follows the existing source-to-generated-HTML architecture and shares `_src/data/products.json`, product editorial, verbatim Judge.me reviews, `_src/variants.js`, the logo symbols and existing images. It uses a dedicated dependency-free Node build because Python is not available in this environment. Existing page outputs and production integrations are untouched.

## Data and assets

- Catalogue availability is the repository snapshot, not live Shopify inventory. The bag uses a separate `lucky-approval-bag` localStorage key.
- Sets use individual variant prices, without an invented discount. Finish or hand changes reconcile the selected options to available variants.
- Gold reviews remain explicitly labelled Carver 01 Gold on both finishes. The 650 total and 4.82 average refer to the supplied snapshot; 77 verbatim reviews are available for browsing in the preview, including critical reviews.
- The misleading local `img/stryker-full-cut.webp` contains a putter. This preview instead uses the visually verified Stryker image from the existing Shopify gallery.
- Remote photography and Archivo require an internet connection. No synthetic product photos, fabricated reviews, or on-body images were introduced.

## Photography still needed

1. A campaign photo centered on the current Carver head and finish, composed with room for the hero headline on desktop and phone.
2. Consistent studio views for Gold, Black, both putters and the hybrid: comparable angle, lighting and scale.
3. Front, back, side and swing photos of real people wearing the polos, with confirmed model size and measurements.
4. Close-ups and a short demonstration of the Carver face and both grinds. The preview currently uses real still photographs.
5. Real customer clips with usage permission. No empty video slots are placed in this preview.

Confirmed garment measurements are needed before expanding the quick size picker into a full apparel product page.

## Verification

`node tools/test-approval-preview.cjs` checks available variants and set reconciliation, stale cart data, responsive overflow, loaded images, links, product selectors, totals, filters, critical reviews, keyboard focus trapping and dismissal, club finder, sold-out Blade, program/story dialogs and demo checkout. It uses a dedicated headless Chrome debugging endpoint on port 9224 (`LUCKY_QA_PORT` overrides it), with the preview server running.

Full-page desktop, tablet and phone screenshots and the latest test report are generated into `approval-preview/qa/` for visual inspection. This is an approval prototype, not a production theme or checkout.
