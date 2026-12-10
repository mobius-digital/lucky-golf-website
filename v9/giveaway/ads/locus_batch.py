"""Load the Fit Your Foursome statics into Locus Studio as one batch.

1. Uploads every finished PNG in out/ to R2 (mobius-amb-media, studio/ref/<24hex>.png)
   with wrangler, so Studio serves it at /api/studio/ref/<id>.png.
2. Writes batch_440.sql: one p_studio_batch row whose brief lines each carry
   `photo` = that URL (a line with a photo means the real image IS the ad).
Run from anywhere:  python locus_batch.py  (then apply the SQL with wrangler d1).
"""
import json, os, secrets, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
WORKER = r'C:\Users\wetzl\OneDrive\Apps\Desktop\Mobius Digital\Mobius Digital Tools\profit\worker'
BASE = 'https://mobius-profit.mobius-digital.workers.dev/api/studio/ref/'
MAP = os.path.join(HERE, 'locus_uploads.json')

LINES = [
    ('ad-a-prize-stack', 'Win all of this. Times four. Real cutouts of every prize item on warm grey, gold x4 badge, prize chips, Enter free.'),
    ('ad-b-photo', 'Win new clubs for your whole foursome. Real Sept 18 putting photo, prize chips, Ends Nov 16, Enter free.'),
    ('ad-c-tag-three', "Tag the 3 you'd take. Real photo, three blank @ lines. Organic / comment bait; enter at the link in bio."),
    ('ad-d-story', 'Story 9:16 of the putting-photo hero: Each of you gets 3 wedges, putter, hybrid, 2 polos, 2 hats. Ends Nov 16.'),
    ('ad-e-receipt', 'Your set. Itemized. Receipt with real product photos: $297 + $229 + $209 + $134 + $58 = $927, then x4 sets. (Overlaps fyf-03: Cole picks one.)'),
    ('ad-f-macro', 'Three of these. For each of you. Real Carver macro with ball on grass. Plus a putter, a hybrid, 2 polos and 2 hats.'),
    ('ad-g-groupchat', 'Group chat skit, "Sunday 7:40 tee time": the prize ad dropped in the thread, "use mine so I get the extra entries". Fit your foursome. (Overlaps fyf-04: Cole picks one.)'),
    ('ad-h-countdown', '4 sets. 1 winner. Ends Nov 16. Real Eclipse Mallet photo on the green.'),
    ('ad-i-whos-in', "Who's in your foursome? Four real club photos, each labeled with the buddy who needs it (the one still carrying a 4-iron, the chunker...)."),
    ('ad-j-lineup', 'One for you. One for each of them. You / Buddy / Buddy / Buddy columns, the same real set four times. (Overlaps fyf-01: Cole picks one.)'),
    ('fyf-01', 'Prize stack x4 (fyf ads chat).'),
    ('fyf-02', 'Sunset putt hero.'),
    ('fyf-02-story', 'Sunset putt hero, story 9:16.'),
    ('fyf-03', 'The set itemized, $927 x4.'),
    ('fyf-04', 'Group chat.'),
    ('fyf-05', 'Notes app: "who I\'m taking if I win".'),
    ('fyf-06', 'Entries stack: buddies +3.'),
    ('fyf-07', 'Stryker hero (Air photo).'),
    ('fyf-07-story', 'Stryker hero, story 9:16.'),
    ('fyf-08', 'Putter: four putters.'),
    ('fyf-09', 'Polos + hats: "looks like it has a sponsor".'),
    ('fyf-10', 'Google search meme.'),
    ('fyf-11', 'Comment reply.'),
    ('fyf-12', 'Scorecard: everybody on this card wins.'),
    ('fyf-13', 'Saturday bet (Air photo).'),
    ('fyf-14', "Reverse: don't send this."),
    ('fyf-15', 'LAST WEEK ONLY (Nov 10 to 16): "Ends Nov 16. Your three are waiting." Not part of the launch set.'),
]


def upload(name):
    path = os.path.join(OUT, name + '.png')
    if not os.path.exists(path):
        print('MISSING', name); return None
    rid = secrets.token_hex(12)
    key = f'mobius-amb-media/studio/ref/{rid}.png'
    r = subprocess.run(['npx.cmd', 'wrangler', 'r2', 'object', 'put', key, '--file', path,
                        '--content-type', 'image/png', '--remote'], cwd=WORKER, capture_output=True, text=True, shell=False)
    if r.returncode != 0:
        print('FAIL', name, r.stderr[-400:]); return None
    print('ok', name, rid)
    return BASE + rid + '.png'


def main():
    done = json.load(open(MAP)) if os.path.exists(MAP) else {}
    for name, _ in LINES:
        if name not in done:
            u = upload(name)
            if u:
                done[name] = u
                json.dump(done, open(MAP, 'w'), indent=1)
    lines = [{'text': f'{name}: {text}', 'inspo': [], 'photo': done.get(name, '')} for name, text in LINES]
    brief = {
        'angle': 'Fit Your Foursome giveaway: one winner, four full sets (3 Carver 02 wedges, Eclipse putter, Stryker hybrid, 2 polos, 2 hats each), about $3,700 in gear, free to enter, ends Nov 16.',
        'why': 'Takomo "Bag for a Buddy" and Stix tag-3 show friend mechanics drive giveaway reach; the prize has to be spelled out (Cole got confused by vague lines).',
        'concept': 'Launch statics, real product pixels only (no AI-drawn products, Cole Oct 13). Every line already has its finished image.',
        'post_copy': 'Win new clubs for your whole foursome. One winner, four full sets: 3 wedges, a putter, a hybrid, 2 polos and 2 hats each. Free to enter at luckygolf.com/pages/giveaway. Ends Nov 16.',
        'testing': 'concepts',
        'lines': lines,
        'source': 'website chat (BFCM plan for lucky golf) + fyf ads chat, 2026-10-13',
        'reference': r'C:\Users\wetzl\Lucky Golf\Website\v9\giveaway\CREATIVE-BRIEF.md',
    }
    setup = {'products': [], 'images': [done[n] for n, _ in LINES if n in done][:12], 'swipe': []}
    bid = secrets.token_hex(12)
    q = lambda s: "'" + s.replace("'", "''") + "'"
    sql = ("INSERT INTO p_studio_batch (id, act_id, num, br_batch_id, name, brief_json, setup_json, plan_json, status) VALUES ("
           f"{q(bid)}, 'brand_lucky_golf', '440', NULL, {q('Fit Your Foursome giveaway: launch statics (real photos only)')}, "
           f"{q(json.dumps(brief, ensure_ascii=False))}, {q(json.dumps(setup))}, NULL, 'draft');\n")
    open(os.path.join(HERE, 'batch_440.sql'), 'w', encoding='utf-8').write(sql)
    print('batch id', bid, 'lines', len(lines), 'with photo', sum(1 for l in lines if l['photo']))


if __name__ == '__main__':
    main()
