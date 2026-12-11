# Build one G1 Chapter 2 lesson deck and its Studio twin. Usage: sh make.sh L1
set -e
L=$1; H=/home/claude/g1c2; KIT=/home/claude/kit; ENGINE=/home/claude/science-decks/Phy1-L5.html
cd $H
LESSON=$L OUT=$H/$L timeout 120 python3 g1comics.py >/dev/null
LESSON=$L OUT=$H/$L timeout 120 python3 frames_g1c2.py >/dev/null
LESSON=$L timeout 300 python3 build_g1c2.py $ENGINE build/$L-engine.html
N=G1-Ch2-$L
timeout 120 python3 sims/embed_g1c2.py build/$L-engine.html
timeout 300 python3 $KIT/apply_newlook.py build/$L-engine.html build/$N.html --cover build/cover-$L.webp --edits $L/edits.json
timeout 300 python3 $KIT/apply_newlook.py build/$L-engine.html build/$N-studio.html --cover build/cover-$L.webp --edits $L/edits.json --studio
timeout 300 python3 $KIT/trim_engine.py build/$N.html build/$N-studio.html
timeout 120 python3 $H/fix_blur.py build/$N.html build/$N-studio.html
ls -la build/$N.html build/$N-studio.html
