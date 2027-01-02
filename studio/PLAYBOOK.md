# Laddoo Gang Toons: how to make an episode

## Name (changed 25 Dec 2026)
- The channel is "Laddoo Gang Toons". Never use the old names "Golu" or "Chiku" in anything a viewer sees: another kids' cartoon channel already uses "Golu Chiku Toons".
- The code still has functions called golu() and chiku(). That is fine: viewers never see them.
- The elephant is Laddoo. The squirrel is Phudki (chosen 25 Dec 2026). Do not use "Chutki": she is a well-known character in another show.
- End card and on-screen titles use "LADDOO GANG", never the old names.

## Series
- Laddoo: baby elephant, always hungry, big "brilliant" plans. Phudki: small, clever squirrel, dragged into every plan.
- Slapstick with almost no dialogue: faces, sound words (THUD!, OOPS!), music. 2D, 1080x1920, 30 fps, about 40 seconds.
- Shape: title in the first 1.5 s, problem, two or three failed tries, big escalation, happy ending, small twist, iris out with "LADDOO GANG".
- Every episode needs a new story, a new prop and, where possible, a new place. Never re-skin an old one.
- Safe for small children: helmets on cycles, no copyable dangerous acts, no real brands or known characters.

## Files
- ep1.py: drawing kit (golu, chiku, props, room). ep2.py: park, balloon, bird, bush. ep3.py: bike, helmet, road, snail, parachute, and the newest scene pattern.
- ep4.py: lane (houses, sun/rain), rain, umbrella, frog, big leaf, stackable pots, stretchy ears (EAR).
- audio.py to audio11.py: sound (run as python3 audio5.py out.wav; set D to the video length). The part before "# 1 opening" in audio.py is the reusable synth kit.
- ep5.py: hill station, train (engine, coach, wagon, riders), passengers (critter, head: bunny, frog, chick, mouse, tortoise), samosa, hand pump, suitcase, mask, puff/smoke, pine, fair (mela), hiccup pose (hk).
- ep6.py: snow scenes (winter, sky, slope, flakes, spine = snowy pine, cabin), snowman (can melt), carrot/chilli, pail, basket, snowball, snow bank, woolly caps (G and K wear them; hat=0 removes), skin(u) turns Laddoo red. audio6.py loads the synth kit from audio5.py, so it is the shortest pattern to copy.
- ep7.py: night camp (nightsky, camp, palm, flies), tent (disco colours, on = brightness), lantern, corn (eaten 0 to 1), living shadows (SH = Laddoo, KSh = Phudki, sil = any drawing as a shadow, on_wall clips to the tent), tent cloth lump, big moon, nightcaps, patchwork quilt. Do not name a function S: the preview code overwrites it. audio7.py: burp, giggle, crickets, sneaky music.
- ep8.py: beach (beach, cpalm, sail; scr scrolls it), jam jar, goo and strand (sticky jam), picnic cloth, bread, beach ball, bucket, starfish, crab, deck chair, parasol, swim ring, boat, sandcastle, smiling wave, pile (things stuck on Laddoo). audio8.py: ukulele strums, sea, squelch.
- ep9.py: contest hall (hall, scr scrolls it, w = wobble; lantern, windo, rival = contestant with a small jelly), judges (table, banner, 10 cards), jelly (a = wobble, lean, sq = squash, ins = draw something inside), mould, tray, trophy, feather, rosette (ros), shear/GW/KW (Laddoo and Phudki wobble like jelly), bj/bsq (bounce height and squash from a list of landing times). audio9.py: wobble (wob), big boing, comic oom-pah music (oom).
- ep10.py: bazaar (bazaar, X scrolls it, st = stalls: fruit, rug, pot, spice; house with domes), parrot (6 colour sets p, mo = beak, wing, cov = covers eyes), perch, melon, mhat (melon hat), pot (matka with lid), croll (carpet roll), carpet (flying), fountain, spice cones, kover (Phudki covers her eyes), say/echo (words; the parrot's are lime green). The camera at y 1130 moves things up 170 px compared with the words. audio10.py: say(t, words, who = g/k/p) gives Laddoo, Phudki and the parrot their own babble voices, baz = bazaar tune, V2 = gliding vowel.
- ep11.py: toy shop (shop, f = floor 1, 2, 3 or 5; toy), living lift (lift: eyes, doors are the mouth, op = doors open 0 to 1, laugh, wow = sad mouth, puff_ = full cheeks, empty = bare shaft, ins = draw people inside; crew puts Laddoo and Phudki in), tongue (red carpet), shaft (lift rushing past floors), balls (ball pit, lev = top), costumes (crown, cape, wig, bow, dress), spring, cup (cupcake), board (snack table), cake. In lift(), give op=.99 or more only when nothing needs hiding behind the doors. audio11.py: 'l' voice for the lift (giggle, ha), ding, door, whizz. It loads its kit from audio10.py and audio5.py, so it is a short pattern to copy.
- Needs: pip install pycairo numpy scipy, plus ffmpeg and the Poppins font.

## Steps
1. Write epN.py by importing the older files and defining scenes, BREAKS and SC.
2. Preview: python3 epN.py sheet a.png 0.5,1.7,... 8 0.24 and look at every scene. Fix cropping, text over faces, hats or props out of place, old names.
3. Render each scene: python3 epN.py seg START_FRAME END_FRAME out.mp4 (two at a time), then concat with -c copy.
4. Write audioN.py, mux with loudnorm I=-15:TP=-1.5, AAC 192k, +faststart.
5. Check stills, length and loudness. Save as episodes/Laddoo_Gang_EpN_Title.mp4 on the `videos` branch.
6. Upload with made_for_kids true, category 1, public. Schedule: one new episode a day, live around 4 pm India time (owner's choice, 25 Dec 2026).

## Episodes
1. The Last Laddoo - public, id sGkVyRB-mwU
2. The Runaway Balloon - public, id xpkejbQQr50
3. Laddoo Learns Cycling - public, id WOFPtasMk2g
4. The Tiny Umbrella - 26 Dec 2026 (India), daily job, public, id gwnMyXQEuxc. Place: rainy village lane. Gags: head/tummy umbrella, leaf full of water, tower of pots, big ears as shelter, one tiny cloud.
5. The Hiccup Train - 27 Dec 2026 (India), daily job, public, id QBjPGJT38HE. Place: hill railway station, then a fair with a ferris wheel. Gags: samosas eaten too fast, hand-pump water fountain, BOO mask in a suitcase, hiccups push the broken train, train flies to the fair, the engine catches the hiccups.
6. The Snowman's Nose - 28 Dec 2026 (India), daily job, public, id OVmrq655xjk. Place: snowy mountain village with a cabin. Gags: Laddoo keeps eating the carrot nose, spicy chilli nose turns him red and melts the snowman, giant snowball rolls downhill with both stuck in it, Laddoo becomes a giant snowman, bunny eats the last nose.
7. The Silly Shadow - 29 Dec 2026 (India), daily job, public, id 5KYJwii6jhM. Place: moonlit jungle camp with a striped tent. Gags: Laddoo's shadow comes alive on the tent, eats the shadow of his corn (real corn goes bare), freezes when looked at, dance-off, Laddoo runs about under the fallen tent, shadow says sorry on the full moon, midnight snack makes Laddoo burp.
8. The Sticky Jam Jar - 30 Dec 2026 (India), daily job, public, id SjYBPWN6qrQ. Place: sunny beach. Gags: jam jar stuck on the trunk, everything sticks to Laddoo (ball, bucket, starfish, Phudki, crab in a chair, parasol, boat), a smiling wave washes them in a swirl and leaves a tidy picnic, sticky high five, crab sneaks off with the jar.
9. The Wobbly Jelly - 31 Dec 2026 (India), daily job, public, id 29y_yKfGQqY. Place: purple contest hall with lanterns and a red carpet. Gags: giant smiling jelly whose wobble is catching (Laddoo, Phudki, lanterns), SHHH freezes everyone, a feather tips it over, Phudki gets stuck inside, jelly bounces down the hall, SPLAT then bounce party with the judges, trophy is jelly too and Laddoo eats it, his tummy wobbles the whole hall.
10. The Copycat Parrot - 1 Jan 2027 (India), daily job, public, id CI7ymyZW0RI. Place: sunny bazaar with domes, stalls and a fountain. Gags: hide and seek, a parrot repeats every giggle, rumble and sneeze and gives Laddoo away (melon pile with melon hat, rolled-up carpet that unrolls in a twirl, pretend fountain statue), giant sneeze sends Phudki off on a flying carpet into a clay pot, the parrot helps find her, one HELLO? is answered by a whole flock.
11. The Ticklish Lift - 2 Jan 2027 (India), daily job, public, id 0o2KbTUSt4c. Place: toy shop with a living, ticklish lift. Gags: pressing the snack button tickles the lift so it goes to the wrong floor (ball flood, quick-change costumes where Laddoo and Phudki are dressed as each other, back to floor 1), Phudki tickles it with her tail, it pops out of the roof on a giant spring, its red-carpet tongue slurps the whole snack table, BURP, it says sorry with a giant cake, then tickles Laddoo back.
(Corrected copies uploaded 25 Dec 2026. Older versions 3yNXjBiJwXw, V9yMiD5FYxI and tBNQn8OnI08 are the owner's to delete. A daily run must not touch them.)

## Ideas
- The Ghost Is a Bedsheet
- Mango Tree Mission
- Kite Day
- The Sleepy Alarm Clock
- Laddoo the Chef
- The Muddy Puddle Race
- The Bubble Bath Parade (too much soap in the bathtub fills the whole village with bubbles)
- The Bouncy Bed (at a mattress shop one tiny jump sends Laddoo bouncing across the whole town)
- The Paint Mix-Up (Laddoo leans on wet paint at a wall-painting day and leaves funny prints on everything)
- The Upside-Down Telescope (at a hilltop observatory Laddoo looks through the wrong end and thinks everything has shrunk)
- The Giggling Garden Hose (the village garden hose has a kink, and the water pops out of every wrong place)
- The Wrong-Way Escalator (at a big shiny shopping centre Laddoo walks and walks but never gets any higher, and his shopping trolley goes up without him)
- The Library Sneaker Squeak (in a very quiet library Laddoo's new shoes squeak with every step, and the squeaks turn into a tune)
- The Kite That Wanted a Friend's Hat (on a windy rooftop a cheeky wind steals one hat after another, and Laddoo ends up wearing all of them)
- The Dancing Washing Line (on a breezy terrace the wet clothes come alive and dance, and Laddoo gets pegged up in the middle of the show)
