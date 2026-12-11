# Build one K326 Chapter 2 lesson deck and its Studio twin. Usage: sh make.sh L1
set -e
L=$1; H=/home/claude/k2; KIT=/home/claude/kit; ENGINE=/home/claude/science-decks/Phy1-L5.html
cd $H
LESSON=$L OUT=$H/$L timeout 120 python3 k2comics.py >/dev/null
LESSON=$L OUT=$H/$L timeout 120 python3 frames_k2.py >/dev/null
LESSON=$L timeout 300 python3 build_k2.py $ENGINE build/$L-engine.html
N=K326-Ch2-$L
timeout 120 python3 sims/embed_k2.py build/$L-engine.html
timeout 300 python3 $KIT/apply_newlook.py build/$L-engine.html build/$N.html --cover build/cover-$L.webp --edits $L/edits.json
timeout 300 python3 $KIT/apply_newlook.py build/$L-engine.html build/$N-studio.html --cover build/cover-$L.webp --edits $L/edits.json --studio
timeout 300 python3 $KIT/trim_engine.py build/$N.html build/$N-studio.html
timeout 120 python3 $H/fix_blur.py build/$N.html build/$N-studio.html
timeout 120 python3 $H/post_k2.py ${L#L} build/$N.html build/$N-studio.html
ls -la build/$N.html build/$N-studio.html
