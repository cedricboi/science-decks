#!/bin/sh
# Play-throughs and the Studio test only (after a small change). Usage: sh tests/run_play.sh L1
export NODE_PATH=/opt/npm-tools/node_modules
H=/home/claude/t11; O=/tmp/t11log2; mkdir -p $O; L=$1; D=$H/build/K223-T11-$L.html
for sz in 1024x768 1180x820 1277x633 1280x720; do timeout 600 node $H/tests/play-$L.js $D $sz > $O/$L-play-$sz.txt 2>&1; done
PLAYWRIGHT_BROWSERS_PATH=/tmp/pwb PLAYWRIGHT_BROWSER=webkit timeout 900 node $H/tests/play-$L.js $D 1024x768 > $O/$L-play-webkit.txt 2>&1
echo ALLDONE > $O/done-$L.txt
