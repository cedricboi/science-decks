#!/bin/sh
# Full check of both K223 Topic 11 decks (11 Dec 2026). Writes one log per check into /tmp/t11log.
export NODE_PATH=/opt/npm-tools/node_modules
K=/home/claude/kit; H=/home/claude/t11; O=/tmp/t11log; mkdir -p $O
IDS1="welcome c1-starter mode-investigate sx-contents sx-c1-p1 sx-c1-vid1 c1-symbols c1-draw-lab sx-c1-key1 c1-meters c1-comic-wire sx-c1-hw1 sx-c1-p2 sx-c1-vote1 sx-c1-vid2 c1-series c1-series-lab sx-c1-key2 sx-c1-pay1 c1-seriesuse c1-calc1 c1-calc2 c1-comic-lights sx-c1-hw2 c1-notes c1-exit sx-c1-sure sx-c1-end"
IDS2="welcome c2-starter mode-investigate sx-contents sx-c2-p1 sx-c2-vote1 sx-c2-vid1 c2-par c2-par-lab sx-c2-key1 sx-c2-pay1 c2-paruse c2-comic-phone sx-c2-hw1 sx-c2-p2 sx-c2-vote2 sx-c2-vid2 c2-whole-lab sx-c2-key2 sx-c2-pay2 c2-calc1 c2-calc2 c2-vault c2-comic-sun sx-c2-hw2 c2-notes c2-exit sx-c2-sure sx-c2-end"
for L in ${1:-L1 L2}; do D=$H/build/K223-T11-$L.html; [ $L = L1 ] && IDS=$IDS1 || IDS=$IDS2
 (cd $K && NL_SIZES=1024x768,1180x820,1277x633,1280x720 timeout 900 node checks.js $D $IDS > $O/$L-checks.txt 2>&1)
 (cd $K && FIT_SIZES=1024x768,1180x820,1277x633,1280x720 timeout 600 node framefit.js $D > $O/$L-framefit.txt 2>&1)
 (cd $K && FIT_SIZES=1024x768,1180x820,1277x633,1280x720 timeout 600 node storyfit.js $D > $O/$L-storyfit.txt 2>&1)
 for t in voicecheck flicker opens warp comics present; do (cd $K && timeout 600 node template/tests/$t.js $D > $O/$L-$t.txt 2>&1); done
 for sz in 1024x768 1180x820 1277x633 1280x720; do timeout 600 node $H/tests/play-$L.js $D $sz > $O/$L-play-$sz.txt 2>&1; done
 PLAYWRIGHT_BROWSERS_PATH=/tmp/pwb PLAYWRIGHT_BROWSER=webkit timeout 900 node $H/tests/play-$L.js $D 1024x768 > $O/$L-play-webkit.txt 2>&1
done
[ "${1:-L1}" = L1 ] && timeout 300 node $H/tests/studio-t11.js $H/build/K223-T11-L1-studio.html c1-draw-lab c1-series-lab > $O/L1-studio.txt 2>&1
[ "${1:-L2}" = L2 ] && timeout 300 node $H/tests/studio-t11.js $H/build/K223-T11-L2-studio.html c2-par-lab c2-whole-lab c2-vault > $O/L2-studio.txt 2>&1
echo ALLDONE > $O/done-${1:-all}.txt
