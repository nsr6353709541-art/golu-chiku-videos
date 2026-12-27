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
- audio.py to audio5.py: sound (run as python3 audio5.py out.wav; set D to the video length). The part before "# 1 opening" in audio.py is the reusable synth kit.
- ep5.py: hill station, train (engine, coach, wagon, riders), passengers (critter, head: bunny, frog, chick, mouse, tortoise), samosa, hand pump, suitcase, mask, puff/smoke, pine, fair (mela), hiccup pose (hk).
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
(Corrected copies uploaded 25 Dec 2026. Older versions 3yNXjBiJwXw, V9yMiD5FYxI and tBNQn8OnI08 are the owner's to delete. A daily run must not touch them.)

## Ideas
- The Ghost Is a Bedsheet
- Mango Tree Mission
- Kite Day
- The Sleepy Alarm Clock
- Laddoo the Chef
- The Muddy Puddle Race
- Snowman in a Hurry (building a snowman on a hill before the sun comes out)
- The Bubble Bath Parade (too much soap in the bathtub fills the whole village with bubbles)
- The Copycat Parrot (a market parrot repeats every sound Laddoo makes at the wrong moment)
