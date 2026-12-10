#!/bin/bash
export NODE_PATH=/home/claude/.npm-global/lib/node_modules; cd /home/claude/qc; mkdir -p fin
lane=$1
if [ "$lane" = A ]; then
 for n in 1 4; do tools/gate.sh $n 1024x768,1277x633,1180x820,1280x720; done
 for n in 1 2 3 4 5; do timeout 1200 node tools/run.js work/K326-Ch1-L$n.html tools/cfg$n.json --webkit --size 1024x768 > fin/wk-L$n.json 2> fin/wk-L$n.err; done
 for n in 1 2 3 4 5; do timeout 900 node tools/labwalk.js work/K326-Ch1-L$n.html --webkit > fin/labwalk-L$n.txt 2>&1; done
else
 for n in 2 3 5; do tools/gate.sh $n 1024x768,1277x633,1180x820,1280x720; done
 for sz in 1024x768 1277x633; do for n in 1 2 3 4 5; do timeout 900 node tools/run.js work/K326-Ch1-L$n.html tools/cfg$n.json --size $sz > fin/cr-L$n-$sz.json 2> fin/cr-L$n-$sz.err; done; done
 rm -rf saves3; mkdir -p saves3
 for n in 1 2 3 4 5; do timeout 300 node tools/savetest.js work/K326-Ch1-L$n-studio.html saves3/L$n > saves3/L$n.txt 2>&1; for k in student twin; do timeout 600 node tools/labwalk.js saves3/L$n/$k.html > saves3/L$n-$k-walk.txt 2>&1; done; done
fi
echo done > fin/$lane.done
