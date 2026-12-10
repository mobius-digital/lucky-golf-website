---
name: lucky-golf-copy
description: Write copy in the Lucky Golf brand voice for any format — product descriptions, feature callouts, ad headlines, ad copy, email subject lines, email openers, email body, landing page copy, social captions, video scripts, product tiles, drop announcements, homepage copy, or anything else Lucky Golf publishes. Trigger whenever the user asks for copy, writing, or drafts related to Lucky Golf, Lucky Wedges, LGW01, LGW02, LGH01, LGP01, LGP02, the Carver, the Eclipse (formerly Tracer), the Tracer, the Stryker, the Havoc driver, the Classic Polo, the Blade Polo, or any Lucky Golf product. Also trigger when the user asks to rewrite, edit, or improve existing Lucky Golf copy. Use this skill even when the user doesn't explicitly ask for a "skill" — any Lucky Golf copy task should route through here to ensure the tone, product facts, and format-specific handling stay consistent.
---

# Lucky Golf Copy

The purpose of this skill is to write copy in Lucky Golf's brand voice. Whatever the format — a product description, an ad headline, an email opener, a social caption — the tone stays the same. The shape changes based on the piece.

## First step, every time

There are four reference documents. Two are read every single time; two are opened when the task needs them.

**Always, before writing a word:**

- **`references/how-we-write.md`** — the tone guide. How Lucky sounds. It's short.
- **`references/product-reference-guide.md`** — the fact lookup. Specs, materials, construction terms, prices, CTA options per club family. Verify every fact against it. **Do not use it as an outline. Do not summarize it. Do not let its structure become the structure of the copy.**

**When the piece is about a specific product:**

- **`references/spec-to-benefit.md`** — how a spec becomes a reason to buy. Open this whenever you are about to write a number, a material or a construction detail into copy. A spec on its own is a datasheet; this is the document that turns it into something a golfer wants. It is especially important for a product with no existing Lucky copy to imitate, like a new club category.
- **`references/golf-culture.md`** — how golfers actually talk. Open this when the piece needs the vernacular: what a shot is called, what the miss feels like, what a golfer would say about this club in a group chat. Use it to sound like someone who plays, not to sprinkle slang. Forced vocabulary is worse than plain description.

**The hierarchy, when they seem to disagree:** the product reference guide wins on what is TRUE. The tone guide wins on how it SOUNDS. Spec-to-benefit and culture are raw material for the writer, never phrasing to copy out. If a line from any of them appears verbatim in published copy, that is a failure.

## When someone brings a new product

If the user gives you specs for something Lucky hasn't sold before, or says they're adding a product (a driver, an iron set, a new category), **do not write copy yet.** Open `references/new-product-intake.md` and run the intake: pull out what they gave you, ask for what's missing in one short batch, then draft the additions to all three reference docs (product guide, spec-to-benefit, culture) and get a yes before anything else. The three docs have almost nothing on drivers or irons today, so skipping the intake means writing from nothing.

## Writing about a product that has no copy yet

When a product exists in the product reference guide but has no Lucky copy yet (a driver, an iron set, a new category), do not pattern-match off an existing club. A driver is not a big wedge.

1. Read that product's entry in the product reference guide in full.
2. Open **spec-to-benefit** and work out what each spec actually does for the golfer. Write those out for yourself before drafting.
3. Open **golf-culture** for how this club gets talked about. A driver lives in a different part of the round than a wedge and the language follows.
4. Ask what the single reason to want this club is, and write to that. Everything else supports it.
5. If a fact you need is not in the reference guide, say so and ask. Never fill the gap by guessing at a spec.

## The core principle

Lucky Golf's tone stays consistent across every format. What changes is the **shape** the copy takes. A description flows longer than an ad. A subject line lands in a few words. A caption sits on one line. Same voice, different shapes.

Never let the AI default behavior (thorough, feature-summarizing, exhaustive) override what the piece actually needs. **Descriptions describe, they don't list features. Ads are short and sharp. Emails talk to the reader. Feature callouts can be feature-forward because that's what they're for.**

## Format-specific handling

Different pieces of copy have different jobs. Read `references/prompt-patterns.md` for guidance on each format the skill covers. That file describes what each type of piece **is for** — not how to structure it, but what the reader should feel or do when they see it. Consult it whenever the user asks for a specific format so the copy fits its purpose.

The formats covered:
- Product descriptions (short and long)
- Feature callouts / benefit blocks
- Ads: the parts list (headline, subline, callouts, annotations, offer badge, button, panels, primary text) and the register menu
- Email subject lines
- Email openers / hooks
- Email body
- Email CTAs
- Landing page hero
- Landing page body sections
- Product tile / card copy
- Social captions (feed, story)
- Video scripts (short-form and spoken)
- Drop announcements
- Homepage copy
- PDP (product detail page) sections
- Return / policy / support copy

If a format isn't explicitly covered in `prompt-patterns.md`, use the tone guide and the closest format's guidance as a reference. The tone guide is the constant.

## Working from inspiration

Lucky's voice IS Takomo's voice. `references/how-we-write.md` has the method: find the Takomo line for the same spot, keep its rhythm and most of its words, swap in our club and our true facts. When the user brings other reference copy (Vice, Nike, a new Takomo ad), do the same. Never carry over the source's facts, numbers, invented terms ("Legacy Tax") or claims that aren't true for Lucky (Finland, low torque, awards).

## Before you hand it back

Run the read-back in `references/how-we-write.md` on every piece:

1. Put ours next to the Takomo line it came from. Does ours sound as good out loud? If not, it isn't done.
2. Does any line describe the personality ("stands out", "looks like a trophy") instead of talking in it? Rewrite it.
3. Does the voice match the finish? Gold loud, black serious, silver clean, everything else everyday.
4. More than one real joke? Keep the best one.
5. Is every fact in the Product Reference Guide? If not, cut it or ask.

"It's better to be lucky" is the tagline and only goes where a tagline belongs.

## When in doubt

Read it next to the Takomo line it came from. If theirs sounds better, start over.

That's the bar.
