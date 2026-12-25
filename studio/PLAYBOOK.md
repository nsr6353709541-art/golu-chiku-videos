# Golu & Chiku Toons: how to make an episode

## Series
- Golu: baby elephant, always hungry, big "brilliant" plans. Chiku: small clever squirrel.
- Slapstick with almost no dialogue: faces, sound words (THUD!, OOPS!), music. 2D, 1080x1920, 30 fps, about 40 seconds.
- Shape: title in the first 1.5 s, problem, two or three failed tries, big escalation, happy ending, small twist, iris out with "GOLU & CHIKU".
- Every episode needs a new story, a new prop and, where possible, a new place. Never re-skin an old one.
- Safe for small children: helmets on cycles, no copyable dangerous acts, no real brands or known characters.

## Files
- ep1.py: drawing kit (golu, chiku, props, room). ep2.py: park, balloon, bird, bush. ep3.py: bike, helmet, road, snail, parachute, and the newest scene pattern.
- audio.py, audio2.py, audio3.py: sound. The part before "# 1 opening" in audio.py is the reusable synth kit.
- Needs: pip install pycairo numpy scipy, plus ffmpeg and the Poppins font.

## Steps
1. Write epN.py by importing the older files and defining scenes, BREAKS and SC.
2. Preview: python3 epN.py sheet a.png 0.5,1.7,... 8 0.24 and look at every scene. Fix cropping, text over faces, hats or props out of place.
3. Render each scene: python3 epN.py seg START_FRAME END_FRAME out.mp4 (two at a time), then concat with -c copy.
4. Write audioN.py, mux with loudnorm I=-15:TP=-1.5, AAC 192k, +faststart.
5. Check stills, length and loudness. Save as episodes/Golu_Chiku_EpN_Title.mp4 on the `videos` branch.
6. Upload with made_for_kids true, category 1, public. Schedule: one new episode a day, live around 4 pm India time (owner's choice, 25 Dec 2026).

## Episodes
1. The Last Laddoo - on YouTube
2. The Runaway Balloon - on YouTube
3. Golu Learns Cycling - uploaded as private, 25 Dec 2026, id tBNQn8OnI08

## Ideas
- The Ghost Is a Bedsheet
- Mango Tree Mission
- Kite Day
- The Sleepy Alarm Clock
- Golu the Chef
- The Muddy Puddle Race
- Chiku's Tiny Umbrella
