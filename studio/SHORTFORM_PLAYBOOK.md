# READ FIRST — owner rules, 27 Nov 2026 (override anything below)

**COVER / FRAME 1 (owner, 29 Nov 2026): always open on the full SERIES COLOUR background (purple/blue/red/green/orange), never cream/white. Cream only for inner scenes.** (Note: Toblerone with a cream cover still got 1,402 views, best of the batch — keep watching, but follow the owner's look.)

**VOICE (owner, 28 Nov 2026): use Kokoro voice `af_heart` ("Heart") for all OMB reels and long videos.**
Run: `python3 /home/claude/studio/lib/kokoro_vo.py <proj> af_heart 0.9` (speed 0.88-0.95 so pace lands ~150-175 wpm). Writes work/vo.wav + comic/cd/align.json directly; no download needed.
Kokoro-82M is Apache-2.0 (commercial OK). Model files: /home/claude/models/kokoro (re-download from github.com/thewh1teagle/kokoro-onnx releases model-files-v1.0 if the container is new). Maya1 is retired. ElevenLabs only if the owner asks, and one take only.
0. **YouTube plan (owner, 27 Nov):** NO reel-Shorts on YouTube except ONE per day = the best-performing Instagram reel. YouTube's main upload is one 5–6 min 16:9 long video per day (LONGFORM_KEY.md, template/paper_wide.py + render_wide.sh). Long-video topics = BUSINESS TRICKS (how companies make you spend: apps, fees, checkout, pricing), not founder biographies. Instagram keeps the daily reels.
1. **Packaging before script.** Pick the idea, then the title and the cover line (frame-1 text) from what people react to instantly. The cover line IS the hook. Write PACKAGING.md (template: PACKAGING_TEMPLATE.md) before any script; the script is written to deliver the package.
2. **Reward in 3–6 s.** Don't only tease. Say the shocking fact itself by second 3–6, THEN open a gap (a question or a fear) that the rest pays off. (Miss: FNH sponge script put "as many bacteria as poop" at ~8 s.)
3. **One topic, deep.** Before writing, study ~10 videos on the SAME topic (not 10 topics): how each opens, turns and closes. Build our own master script from the best moves (never copy lines, never mention other creators), and tell the body as a short story.
4. **Mix three reel types** across the week, not only quips:
   - quips: myths and shocking stats → shares and follows (what we've made so far)
   - tips: practical how-tos people want to keep → saves
   - clips: personal or behind-the-scenes (how a reel was researched or made, what we got wrong) → comments
5. **Word discipline.** ~75 words = 30 s, ~150 words = 60 s. Cut every word that doesn't earn its place; if it's still long, split it into two reels. Short, punchy lines. Hindi channels: natural Hinglish. OMB: plain American English.
6. **Gate:** `python3 tools/script_check.py <project>` must print PASS before TTS (it checks PACKAGING.md exists, the word budget, and that the reward lands by ~6 s).
- Self-check on 27 Nov batch: scripts ran 100–120 words (43–46 s) and the first fact sometimes landed after 6 s. Too long → next batch targets 75–80 words for quips/tips.

# OMB Short-Form Playbook (Lego-brick method, adopted 24 Nov 2026)

Content = data + psychology. Every reel is a stack of 11 bricks. Keep most bricks that already work, change 1–3 on purpose, and write down which brick was tested.

## The 11 bricks (fill this sheet in `projects/<slug>/BRICKS.md` before writing vo_lines)
| Brick | What to decide | OMB default |
|---|---|---|
| 1 Format | Breakdown / Scenario ("you're the customer…") / Hero's journey / Experiment / Myth vs fact / List | rotate; never two of the same format back to back |
| 2 Topic | the subject (company, trick, idea) | must be on-target: business, money, marketing |
| 3 Seed | the one-line premise a stranger repeats to a friend | write it first, ≤12 words |
| 4 Substance | the facts / numbers / quote that make it feel true | 2 sources each, one big number |
| 5 Text hook | words on frame 1 (MOST important) | ≤6 words, a contradiction or number; readable in 1 s |
| 6 Visual hook | what moves on frame 1 | a prop already in motion that shows the puzzle (price tags, B- grade, $20B cheque) |
| 7 Spoken hook | first sentence | says the same promise as the text hook in different words; no "Pick one / We all know" |
| 8 Story structure | rehooks every 5–7 s, Q&A turns, payoff last calling back to the hook | end the moment the payoff lands |
| 9 CTA | what we want next | soft: final slide line "FOLLOW FOR DAILY BUSINESS BREAKDOWNS" + caption question; agency offer only in bio/caption, never in voice |
| 10 Visual layout | ESSAY look: cream + dark slides, Anton caps, one accent block | colour = series |
| 11 Elements | signature bits: page counter, series label, shakes, SFX hits | keep |

## Hook rules (text > visual > spoken)
- Frame 1 must make sense with the sound OFF.
- Text hook and visual hook must agree (number on screen + the object it's about).
- Spoken hook lands the surprise in the first 3 s; first useful fact by ~4 s.
- Best patterns so far: hidden-cost/contradiction ("Nobody chose this price…"), underdog number ("Zero points…").

## Improvement loop (one hypothesis per reel)
Each reel's BRICKS.md ends with: `HYPOTHESIS: changing <brick> from X to Y should raise <views/retention>`.
Every day: read views per reel (Metricool / IG grid), log them below, keep the winning brick, swap a losing one.

## Results log
| Date | Reel | Series | Format | Text hook | Views (IG, 24 Nov) | Note |
|---|---|---|---|---|---|---|
| 23 Nov | Decoy price | Purple | Experiment | prices $59/$125/$125 | 1,662 | WIN: visual puzzle on frame 1, money + psychology |
| 23 Nov | Kobe | old paper | Hero's journey | "Zero points to five titles" | 1,185 | WIN: underdog number contrast |
| 23 Nov | Bezos age-80 | Orange | Breakdown | "THE AGE-80 TEST." | 210 | quote-led, abstract prop |
| 23 Nov | Holiday lights | Green | Breakdown | "GET PAID TO HANG LIGHTS." | 247 | |
| 23 Nov | Sriracha | Red | Hero's journey | (sauce + farm) | 201 | |
| 24 Nov | Raising Cane's | Red | Hero's journey | "LOWEST GRADE." | 178 | early |
| 23 Nov | Scrub Daddy | old paper | Hero's journey | "From scrap box to $220M" | 160 | |
| 24 Nov | Visa | Blue | Breakdown | "NEVER LENDS. STILL MAKES $20B." | 142 | |
| 24 Nov | Car wash stamps | Purple | Experiment | "2 FREE STAMPS. ALMOST 2X." | 140 | early |

Reading so far (small sample): the two winners both put a concrete puzzle/contrast on frame 1 (three price tags; zero → five titles). Next tests: more Experiment/Scenario formats; frame-1 visuals that are the puzzle itself; "you" framing (viewer is the customer).

## Script system (strategy -> execution), added 24 Nov 2026
Strategy (decide before writing):
1. Purpose: one goal per reel (follow / save / comment) and the one thing the viewer should remember.
2. Audience: small-business owners and curious US viewers; name their pain ("customers can't decide", "ads cost too much") in their words.
3. Structure: HOOK -> BUILD -> DELIVER -> CLOSE.
4. Value every line: each line must teach, surprise or move the story. Value early (first fact by ~4 s), value often.
5. Drive action: close with one clear, simple thing to do ("take one away"), said with conviction.
Execution:
1. Research: real study / case, two sources, and the honest limits (a caveat line builds trust and is a free rehook).
2. Hook: attention in the first seconds via curiosity or a bold statement; make them need the answer.
3. Build: clear sections, natural conversational flow, support with a story or example.
4. Refine: cut fluff and filler, read it out loud, keep it crisp.
5. Test: log retention/views, iterate (Results log above).
Script sheet = BRICKS.md + a line-by-line tag: each vo line tagged HOOK / BUILD / DELIVER / CLOSE and with its value (fact, turn, or takeaway). Any line with no value gets cut.

## Data pull 25 Nov 2026 03:15 IST (Metricool, IG reels: views / 3-s skip rate / avg watch s)
Top: Black Friday 2394/43/15.3 · McDonald's rent 2247/45/13.3 · Chick-fil-A Sundays 1975/30/16.7 · IKEA meatballs 1911/28/16.8 · Decoy 1889/40/15.7 · LEGO tires 1863/26/15.1 · Coke Santa 1552/27/15.6 · Kobe 1547/28/19.8 · Rolex 1521/44/13.1 · Delta card 1500/27/22.1 · Yue Yuen 1415/32/12.2 · Purple Cow 954/60/7.2
Low (essay, 23-24 Nov): Bezos 317 · Holiday lights 301 · Sriracha 299 · Canes 193 · Scrub Daddy 182 · Google/Apple 170 · Notary 164 · Car-wash stamps 165 · Visa 156 · Blakely 150
Reading: winners = a FAMOUS brand or day everyone knows + a "you've been wrong" contradiction in the first line, skip rate ~26-30%, avg watch 15-17 s. Recent essay reels: skip 42-55%, avg watch 9-12 s. Some of the gap is age/time-of-post, but frame 1 is losing people.
Change for 25 Nov batch: famous brand/person named in text hook + spoken hook (IKEA, Nintendo, Spotify, Steve Jobs; Texas law = timely Thanksgiving), shorter scripts (34-43 s).

## Audit 25 Nov 2026 23:10 IST (owner asked: check YT + IG, find issues)
- All 36 posts 23-25 Nov published OK (no failures). Metricool analytics lag: IG data ends 24 Nov ~18:00 UTC, YT data ends 23 Nov, so 25 Nov reels are not measured yet.
- Volume: 24 Nov had 11 OMB posts (old schedule + extra slots overlapped), some 13 min apart. Rule now: max 5/day, >= 2 h apart.
- IG captions: winners open with the fact itself; since 23 Nov captions open with "Mind Tricks N° 03:" etc. Fix: hook first, series label last.
- Hashtags: #oopsmybusiness / #businessexplained dropped from new captions. Fix: keep them.
- Frame 1: winners showed the famous thing big; essay reels open on big headline text + small prop -> 3-s skip 42-55% vs ~27%. Fix: big moving prop + 2-4 word text hook.
- Shares ~0 on almost all new reels (Kobe 20, Black Friday 6, McDonald's 5). Fix: end on a send-worthy line.
- YouTube: 6-827 views per Short, avg view 5-22 s; IKEA meatballs best (827).

## Results log — 26 Nov 2026 (IG, Metricool, 24–25 Nov posts)
- Winners: Decoy price 1,894 views (skip 40.5%), IKEA effect 1,629 (skip 30.1%), Jam choice 1,490 (skip 27.4%, avg watch 22 s). All three = psychology/pricing tricks with a number in the hook.
- Middle: Texas cottage food 507 (skip 33.8%), Sriracha 322.
- Losers: case studies / founder / money explained 145–207 views, skip 41–58% (Jobs 58%, Canes 55%, Blakely 53%).
- Takeaway: Mind Tricks format earns ~8x the others. Keep 1 Mind Tricks daily, test a 2nd psychology-angle reel in another slot; for case studies open on the trick/number, not the person.
- Shares/saves still ~0. Send-this endings started 26 Nov; check on 28 Nov.
- New format on trial: DOC look (see DOC_STYLE.md), first test = Fort Knox $42.22/oz.

## 27 Nov 2026 batch notes
- New default look: PAPER story (studio/template/paper_story.py, data-driven scenes; paper_mix.py SFX from the spec; paper_sheet.py stills with safe-zone guides). One paper colour per series.
- Voice: Maya1 calm-narrator description renders ~150–170 wpm, UTMOS ~4.5. Owner-picked ElevenLabs takes can be dropped in with tools/ext_vo.py (our workspace can't download from ElevenLabs).
- Never run Maya TTS while a render is running: llama.cpp + 3 render procs on 2 CPUs/8 GB caused one OOM-killed TTS and one dropped render chunk. Check final duration == voice duration before hosting.
- Before writing, grep topics.md for the topic (popcorn/De Beers/Costco/Pet Rock were repeats — caught 3 of 4).
- Images: Openverse API (cc0/pdm, source=wikimedia) + direct 1280px thumbnails works; Commons API is rate-limited. Render generic props (bubble film, a plain tin, a phone-book page) when no CC0 photo exists. No owner song in posted reels (copyright).
