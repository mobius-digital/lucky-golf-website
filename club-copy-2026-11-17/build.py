"""Club page copy (Cole's approved Takomo pass, Nov 13-17) into the theme. Preview only.

    python club-copy-2026-11-17/build.py

Reads the live v7.4 files in base/ (pulled from theme 172233359637) and writes theme/:
  sections/lg-club-main.liquid   buy-box description may run to several paragraphs (one per line);
                                 a drop-down titled "-" is hidden
  sections/lg-club-specs.liquid  "Hide the four-number card" + "Clubs tab rows" override settings
  sections/lg-club-tiles.liquid  new (hand-written): heading + up to 4 tiles
  sections/lg-club-copy.liquid   new (hand-written): main section + quick list
  templates/product.club-{blade,mallet,carver-gold,stryker}.json   copy in section settings
  templates/product.club-{havoc,irons}.json                        new, for the Jan launches

Copy source: the approved comparison page https://claude.ai/artifact/V5qyZ8dDXGnjUyGbxzSpky
(builder CLUBS / TILES / BLADE_BOX). Locked: putter buy boxes, tiles, main sections, quick lists;
Carver, Stryker, Havoc, LGI01 main sections + quick lists (+ Havoc's four tiles). All four club buy boxes locked Nov 17-18; v7.5 lg-club-main (BF deal bar) is the base.
Nothing here writes product data: every word sits in theme settings.
"""
import io, json, os, re, copy

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "base")
OUT = os.path.join(HERE, "theme")

def rd(p):
    return io.open(os.path.join(BASE, p), encoding="utf-8").read()

def wr(p, s):
    f = os.path.join(OUT, p)
    os.makedirs(os.path.dirname(f), exist_ok=True)
    io.open(f, "w", encoding="utf-8", newline="\n").write(s)

def tpl(name):
    t = rd(f"templates/{name}").replace("\r", "")
    return json.loads(t[t.index("{"):])

# ---------------------------------------------------------------- copy (verbatim from the approved page)
TILE_HEAD = "Precision-milled. Carefully weighted."
TILE2 = ("A precision-milled head.", "Bold and clean. Machined from stainless steel and finished in gold.")
TILE3 = ("Crisp feel and clear feedback on contact.", "A firm, solid feel off the face, and the same feedback on every putt.")
BLADE_T1 = ("A clear view of the ball and top line.", "A heel-mounted shaft, with the weight set close to the face. Stability with a clean look at address.")
MALLET_T1 = ("A clear view of the ball and top line.", "A larger head that frames the ball, with the weight set deep and wide. Forgiveness with a clean look at address.")

C = {
 "blade": dict(
  box=["A blade that looks as good as it rolls. The Eclipse Blade is a fully milled blade putter that offers stability, a clean look at address and a crisp, responsive feel.",
       "You'll feel the difference between a good putt and a great one. The Eclipse Blade balances feel and distance control, and it's built like the big names' putters without the price tag.",
       "Comes assembled with our Lucky jumbo pistol grip and a headcover."],
  head="The Eclipse Blade combines a traditional shape with a bold finish.",
  body=["Blade putters have a reputation for being hard to putt with. The Eclipse is here to make one easier to trust.",
        "It's a high-performing putter with a compact, wide-blade shape. The center of gravity sits close to the face, which gives you a clean look at address and keeps the head stable through the stroke. The result is a balance of forgiveness and control.",
        "The head is machined from 431 stainless steel. This gives you instant feedback you can hear and feel. You know when you've struck a putt solid and when you haven't, so you learn how far each stroke rolls and can dial in your distance. The milled face is finished for a traditional, responsive and soft feel.",
        "Finished in gold."],
  quick=[("Type","Blade putter"),("Characteristics","Stability with distance control"),("Design","Clean and bold. No visual noise."),("For who","Golfers who prioritize stability, control and feel"),("HCP range","All")]),
 "mallet": dict(
  box=["A mallet that looks as good as it rolls. The Eclipse Mallet is a fully milled mallet putter that offers stability for more forgiveness, a clean look at address and a soft, solid feel.",
       "You'll feel the difference between a good putt and a great one. The Eclipse Mallet balances forgiveness and control, and it's built like the big names' putters without the price tag.",
       "Comes assembled with our Lucky oversized 3.0 grip and a headcover."],
  head="The Eclipse Mallet combines a forgiving shape with a bold finish.",
  body=["Mallet putters have a reputation for being easy to putt with. The Eclipse is here to give you that with the feel of a milled head.",
        "It's a high-performing putter with a larger mallet shape. The center of gravity sits deep in the head, which keeps the face stable on off-center putts and makes it easy to aim at address. The result is a balance of forgiveness and control.",
        "The head is machined from 304 stainless steel. This gives you instant feedback you can hear and feel. You know when you've struck a putt solid and when you haven't, so you can make your stroke more repeatable. The milled face is finished for a traditional, responsive and soft feel.",
        "Finished in gold."],
  quick=[("Type","Mallet putter"),("Characteristics","Stability and more forgiveness than the Eclipse Blade"),("Design","Clean and bold. No extra complexity."),("For who","Golfers who prioritize forgiveness and feel"),("HCP range","All")]),
 "carver-gold": dict(
  head="The Carver 02 combines a forged head with a dual-texture face.",
  body=["From the fairway to the fringe, the Carver 02 gets it close. A forged head for a soft feel, a dual-texture face of micro-grooves and sandblasting for consistent spin, and six lofts and two grinds to build your wedges around your game.",
        "K grind: full shots. A wide, flat sole that sits square behind the ball and moves cleanly through the turf. This grind is for full swings and square-face shots.",
        "S grind: versatility. A narrower sole that lets you open the face and slide under the ball. This grind is for versatility from any lie."],
  quick=[("Type","Forged wedge"),("Characteristics","Consistent spin and flight, with a responsive feel in any conditions"),("Design","Forged wedge with a dual-texture face, in gold or black."),("For who","Any golfer. Whether you're a bunker magician or in need of maximum forgiveness, the Carver 02 has you covered."),("HCP range","All")]),
 "stryker": dict(
  head="Make the hard shots feel easy.",
  body=["Long irons have a reputation for being one of the hardest clubs in the bag. The Stryker is designed to make long shots easier to trust.",
        "Its easy-launching, forgiving design produces a high, stable ball flight, giving you control on long shots from the fairway or the rough.",
        "The Flex Channel face helps preserve ball speed on off-center strikes. The titanium head keeps the center of gravity low for an easier launch, while the Glide Sole moves cleanly through turf and rough.",
        "Available in 19 degrees, right or left hand, with a stiff shaft."],
  quick=[("Type","Hybrid"),("Characteristics","Easy launch, forgiveness and a stable flight"),("Design","Bold and modern. Gold face, black crown."),("For who","Golfers who prioritize accuracy, forgiveness and a dependable long game over their long irons."),("HCP range","All")]),
 "havoc": dict(
  head="The Havoc keeps off-center strikes in play.",
  tiles=[("A face designed for forgiveness.", "A variable-thickness face with bulge and roll keeps off-center strikes consistent and closer to the fairway."),
         ("Speed across the face.", "An SP700 titanium face gives you more ball speed on the drives you flush, and less speed lost on the ones you don't."),
         ("Optimized weighting.", "Three interchangeable weights increase MOI for greater forgiveness. Move the heavy weight toward the heel or toe to tune your ball flight."),
         ("Fully customizable for your game.", "Eight adapter settings change loft, lie and face angle in seconds.")],
  quick=[("Type","Driver"),("Characteristics","Forgiveness, speed and adjustability"),("Design","Matte gold. Your buddies will want a rip."),("For who","Golfers who want tee shots to feel more repeatable and less like a prayer."),("HCP range","Low to mid")]),
 "irons": dict(
  head="The distance and forgiveness you need, in a shape you'll love.",
  body=["With modern tech in a players shape, the LGI01 performs like the big names' sets. It delivers a buttery feel, repeatable distance, and enough forgiveness to keep your misses on the green."],
  quick=[("For who","If you've outgrown game-improvement irons but still want forgiveness, this is for you. Built for solid ball-strikers who want distance, forgiveness and feedback."),
         ("Key tech","Hollow-body 17-4 stainless steel build. A strong, thin 455 maraging steel face that flexes at impact for more ball speed. Progressive weighting optimizes launch and trajectory throughout the set."),
         ("Design","A players shape with a thin top line and a little offset, hiding a face built for speed."),
         ("Ideal HCP range","5 to 25")]),
}

BOX = {
 "carver": ["The wedge that started it all. The Carver 02 combines responsive feel and consistency with the versatility to play any lie. Forged in a K or S grind, in gold or black, it's still the fan favorite.",
            "Comes with our stock Lucky grip: green on the K grind, white on the S grind."],
 "stryker": ["Easy launch, forgiveness, and a high, stable flight built for accuracy from any lie. The Stryker hybrid is designed to help you replace your long iron and make confident swings from the fairway or the rough.",
             "A bold gold finish completes a hybrid that plays as good as it looks.",
             "Available in 19 degrees with a stiff shaft. Comes with our stock Lucky grip."],
 "havoc": ["Let it rip. The Havoc driver is built for players who value speed and consistency, even on off-center strikes. Featuring a titanium face and moveable weights, Lucky's new driver delivers easy launch and more forgiveness, tuned to your swing.",
           "Reliable off the face. No big-name price. Gold from every angle.",
           "Comes with your choice of the Lucky stock shaft (R or S) or the KBS PGW 60 (S or X), plus a headcover and a wrench."],
 "irons": ["Modern tech in a players shape. The LGI01 combines repeatable distance and forgiveness with a buttery feel. Beneath its compact profile lies a hollow body and a fast 455 maraging steel face, engineered to protect off-center hits.",
           "Seven irons, 4 through PW, with your choice of Lucky steel (S) or KBS Tour (S or X)."],
}

# Putter tile media: the loops already on each product (club_specs_v2.tech), re-matched to the new tiles.
# Tile 1 (the look at address) = the address loop, tile 2 (the head) = the milling loop,
# tile 3 (the feel) = a product photo (the toe-hang drawing comes off, as approved).
V = "https://cdn.shopify.com/videos/c/vp/{0}/{0}.HD-720p-{1}.mp4"
P = "https://cdn.shopify.com/s/files/1/2286/3149/files/preview_images/{0}.thumbnail.0000000000.jpg"
MEDIA = {
 "blade": [(V.format("73c2fa037c0b4912a394b13264b007bc", "1.6Mbps-96861767"), P.format("73c2fa037c0b4912a394b13264b007bc"), 0),
           (V.format("0a0b70f44c80416c87c12682476b23af", "3.0Mbps-96861766"), P.format("0a0b70f44c80416c87c12682476b23af"), 0),
           ("", "", 3)],
 "mallet": [(V.format("1b881115ffd64767b8018f6984efc8d7", "1.6Mbps-96861769"), P.format("1b881115ffd64767b8018f6984efc8d7"), 0),
            (V.format("e0a3e385e0b341debfee320b5d51df85", "1.6Mbps-96861768"), P.format("e0a3e385e0b341debfee320b5d51df85"), 0),
            ("", "", 3)],
}

# Spec sheet fixes. Blade grip = Lucky jumbo pistol (Cole). Clubs tab drops the product's
# "Headcover: Not included" row (the approved copy says a headcover comes with it; see flag).
SPEC_ROWS = {
 "blade": dict(club="Head shape: Blade\nConstruction: Fully CNC-milled\nMaterial: 431 stainless steel\nHead weight: 385 g\nLoft: 3.5 degrees\nLie: 72 degrees\nLength: 35 inches\nFinish: Gold\nHand: Right",
               grip="Grip: Lucky jumbo pistol"),
 "mallet": dict(club="Head shape: Mallet\nConstruction: Fully CNC-milled\nMaterial: 304 stainless steel\nHead weight: 365 g\nLoft: 3.5 degrees\nLie: 72 degrees\nLength: 35 inches\nFinish: Gold\nHand: Right and left"),
}

def quick(q): return "\n".join(f"{a}: {b}" for a, b in q)

def copy_section(c):
    return {"type": "lg-club-copy", "settings": {"heading": c.get("head", ""), "body": "\n".join(c.get("body", [])), "list": quick(c["quick"])}}

def tiles_section(head, tiles, media=None):
    blocks, order = {}, []
    for i, (t, b) in enumerate(tiles):
        st = {"title": t, "body": b}
        if media:
            vid, poster, n = media[i]
            if vid: st.update(vid=vid, poster=poster)
            if n: st["media_n"] = n
        blocks[f"t{i+1}"] = {"type": "tile", "settings": st}
        order.append(f"t{i+1}")
    return {"type": "lg-club-tiles", "settings": {"heading": head}, "blocks": blocks, "block_order": order}

def put_after(order, new, after):
    order = [o for o in order if o != new]
    order.insert(order.index(after) + 1, new)
    return order

# ---------------------------------------------------------------- sections
main = rd("sections/lg-club-main.liquid").replace("\r", "")
old_lede = '    <p class="lg-body" data-lede>{{ p_lede }}</p>\n'
assert old_lede in main
main = main.replace(old_lede,
 "    {%- comment -%} Nov 17: the description may run to several paragraphs, one per line. The first one is the line a finish swaps. {%- endcomment -%}\n"
 "    {%- assign ledes = p_lede | newline_to_br | split: '<br />' -%}\n"
 "    <p class=\"lg-body\" data-lede>{{ ledes[0] | strip }}</p>\n"
 "    {%- for l in ledes offset: 1 -%}{%- assign ll = l | strip -%}{%- if ll != blank %}<p class=\"lg-body lede-more\">{{ ll }}</p>{% endif -%}{%- endfor -%}\n")
# a drop-down titled "-" is hidden (count + render)
n_dt = main.count("{%- assign dt = s[kt] | default: c.details[forloop.index0][0] -%}")
assert n_dt == 2, n_dt
main = main.replace("{%- assign dt = s[kt] | default: c.details[forloop.index0][0] -%}",
                    "{%- assign dt = s[kt] | default: c.details[forloop.index0][0] -%}{%- if dt == '-' %}{% assign dt = '' %}{% endif -%}")
main = main.replace('"id": "p_lede",\n      "label": "Description"', '"id": "p_lede",\n      "label": "Description",\n      "info": "One paragraph per line"')
assert '"info": "One paragraph per line"' in main
main = main.replace('"label": "Drop-down 2 title"', '"label": "Drop-down 2 title",\n      "info": "A single - hides this drop-down"')
wr("sections/lg-club-main.liquid", main)

specs = rd("sections/lg-club-specs.liquid").replace("\r", "")
old_mon = '  <div class="lg-monitor">'
assert specs.count(old_mon) == 1
specs = specs.replace(old_mon, '  {%- unless s.hide_monitor -%}\n  <div class="lg-monitor">')
# close the unless after the monitor block: the block ends right before "  {%- if sp.tabs -%}"
anchor = "  {%- if sp.tabs -%}"
assert specs.count(anchor) == 1
specs = specs.replace(anchor, "  {%- endunless -%}\n" + anchor)
old_club = "{%- capture club_rows -%}{%- for r in rows -%}"
assert specs.count(old_club) == 1
specs = specs.replace(old_club,
 "{%- capture club_rows -%}{%- if s.p_club_rows != blank -%}{%- assign ls = s.p_club_rows | newline_to_br | split: '<br />' -%}{%- for l in ls -%}{%- assign kv = l | strip | split: ':' -%}{%- if kv.size > 1 -%}<tr><th scope=\"row\">{{ kv[0] | strip }}</th><td>{{ l | strip | remove_first: kv[0] | remove_first: ':' | strip }}</td></tr>{%- endif -%}{%- endfor -%}{%- else -%}{%- for r in rows -%}")
old_end = "<tr><th scope=\"row\">{{ r[0] }}</th><td>{{ r[1] }}</td></tr>{%- endunless -%}{%- endfor -%}{%- endcapture -%}"
assert specs.count(old_end) == 1
specs = specs.replace(old_end, "<tr><th scope=\"row\">{{ r[0] }}</th><td>{{ r[1] }}</td></tr>{%- endunless -%}{%- endfor -%}{%- endif -%}{%- endcapture -%}")
old_set = '    {\n      "type": "textarea",\n      "id": "p_shaft_rows",'
assert specs.count(old_set) == 1
specs = specs.replace(old_set,
 '    {\n      "type": "checkbox",\n      "id": "hide_monitor",\n      "label": "Hide the four-number card",\n      "default": false\n    },\n'
 '    {\n      "type": "textarea",\n      "id": "p_club_rows",\n      "label": "Clubs tab (optional)",\n      "info": "One line per row, Label: value. Empty uses the product\'s rows."\n    },\n' + old_set)
wr("sections/lg-club-specs.liquid", specs)

# ---------------------------------------------------------------- templates
HEAD = "/*\n * Club page copy, Takomo pass (approved Nov 13-17). Built by club-copy-2026-11-17/build.py.\n */\n"
def out_tpl(name, j):
    m = j["sections"].get("main", {})
    first = m.get("settings", {}).get("p_lede", "").split("\n")[0]
    for b in m.get("blocks", {}).values():
        if b.get("type") == "finish" and first and b.get("settings", {}).get("lede"):
            b["settings"]["lede"] = first   # a finish's own line would replace the approved first paragraph
    s = json.dumps(j, ensure_ascii=False, indent=2)
    assert "—" not in s and "–" not in s, f"dash in {name}"
    wr(f"templates/{name}", HEAD + s + "\n")

for k in ("blade", "mallet"):
    j = tpl(f"product.club-{k}.json"); c = C[k]; S = j["sections"]
    S["main"]["settings"]["p_lede"] = "\n".join(c["box"])
    S["main"]["settings"]["p_d2_t"] = "-"       # "What's in the box" said no headcover; the box line now says it
    S["tiles"] = tiles_section(TILE_HEAD, [BLADE_T1 if k == "blade" else MALLET_T1, TILE2, TILE3], MEDIA[k])
    S["copy"] = copy_section(c)
    for off in ("film", "tech", "pick"):
        S[off]["disabled"] = True
    sp = S["specs"]["settings"]; sp["hide_monitor"] = True; sp["p_club_rows"] = SPEC_ROWS[k]["club"]
    if "grip" in SPEC_ROWS[k]: sp["p_grip_rows"] = SPEC_ROWS[k]["grip"]
    m = S["more"]["settings"]
    m["p_m4_line"] = "Cut for a blade head." if k == "blade" else "Cut for a mallet head."
    o = put_after(j["order"], "tiles", "main"); o = put_after(o, "copy", "tiles")
    j["order"] = o
    out_tpl(f"product.club-{k}.json", j)

for k in ("carver-gold", "carver-black", "stryker"):
    j = tpl(f"product.club-{k}.json"); S = j["sections"]
    S["copy"] = copy_section(C["carver-gold" if k.startswith("carver") else k])
    S["main"]["settings"]["p_lede"] = "\n".join(BOX["carver" if k.startswith("carver") else k])
    if k == "stryker": S["specs"]["settings"]["p_head"] = "One loft, stupidly easy to launch."
    S["film"]["disabled"] = True                # its heading + line are what the main section now says
    S["tech"]["disabled"] = True                # the same build facts, said again
    if k.startswith("carver"): S["grinds"]["disabled"] = True   # K and S now live in the main section
    j["order"] = put_after(j["order"], "copy", "main")
    out_tpl(f"product.club-{k}.json", j)

# Havoc + LGI01: new templates, built off the Stryker's. Their buy boxes are not written yet, so the
# description falls back to the product's own (draft) description. Main section + quick list only.
for k, label in (("havoc", "Drivers"), ("irons", "Irons")):
    j = tpl("product.club-stryker.json"); S = j["sections"]; c = C[k]
    ms = S["main"]["settings"]
    for key in [x for x in ms if x.startswith("p_")]: del ms[key]
    ms["crumb2_label"] = label; ms.pop("crumb2_url", None)
    ms["p_lede"] = "\n".join(BOX[k])
    keep = {"main": S["main"], "wild": S["wild"], "reviews": S["reviews"], "more": S["more"]}
    keep["reviews"] = copy.deepcopy(S["reviews"]); keep["reviews"]["settings"] = {k2: v for k2, v in S["reviews"]["settings"].items() if not k2.startswith("p_")}
    if "tiles" in c:
        keep["tiles"] = tiles_section(c["head"], c["tiles"])
        keep["copy"] = {"type": "lg-club-copy", "settings": {"list": quick(c["quick"])}}
        order = ["main", "tiles", "copy", "wild", "reviews", "more"]
    else:
        keep["copy"] = copy_section(c)
        order = ["main", "copy", "wild", "reviews", "more"]
    out_tpl(f"product.club-{k}.json", {"sections": keep, "order": order})

for f in ("lg-club-tiles.liquid", "lg-club-copy.liquid"):
    assert os.path.exists(os.path.join(OUT, "sections", f)), f
print("ok")
