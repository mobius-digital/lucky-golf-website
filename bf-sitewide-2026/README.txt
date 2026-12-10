Black Friday 2026 sitewide pieces, pushed to the test theme "BF page v2 test (Oct 27)" (171935793429) on 2026-10-29.
These copies are built on the LIVE theme's versions of each file (not the site-v9-board branch copies), so pushing them
changes nothing else on the site. What each does:
- snippets/lg-cs.liquid + config/settings_data.json (cs_*): the Carver sets offer switch now runs Black Friday
  (VIP/LUCKYMAIL from Oct 28, public Nov 27, ends Dec 1), counts every club in the bag, $50 off 2 / $100 off 3+.
- sections/header-group.json: gold "Black Friday" link first in the menu. Bar line comes from cs_bar.
- sections/lg-club-main.liquid: Carver keeps its 1/2/3 tiles; other clubs get the ladder tiles; "Starts Nov 27" note before.
- sections/lg-bf-home.liquid + templates/index.json: Black Friday band on top of the homepage.
- assets/lucky-site.js/.css: bag link says "See the deals"; foil menu link; PDP note styles.
Note: this replaces the Carver sets offer (Oct 26 to 30) on the test theme only.

2026-11-01 (Early Black Friday, no gifts): the towel + divot tool belong to the postcard (LUCKYMAIL) stage and to Nov 24 on, not to Early Black Friday.
Pushed to the LIVE theme 171935793429: sections/lg-bfcm.liquid + assets/lg-bfcm.js (early stage drops every gift line), config/settings_data.json (cs_bar, cs_strip, cs_msg1-3 without gifts, new cs_gifts=false), config/settings_schema.json (new cs_gifts checkbox), templates/index.json (home band gifts line), sections/lg-club-main.liquid (gift tile + "+ free gifts" + the starts-soon line only when cs_gifts is on).
Rollback: the pre-change live files are in rollback-2026-11-01-early-no-gifts/ (full theme minus media). From Nov 24: tick cs_gifts, set cs_t2/cs_t3 to 50/100 and rewrite cs_bar/cs_strip/cs_msg1-3.
