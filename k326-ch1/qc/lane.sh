#!/bin/bash
export NODE_PATH=/home/claude/.npm-global/lib/node_modules; cd /home/claude/qc
for spec in "$@"; do n=${spec%%:*}; sz=${spec#*:}; timeout 900 node tools/run.js work/K326-Ch1-L$n.html tools/cfg$n.json --size $sz > runs2/L$n-$sz.json 2>runs2/L$n-$sz.err; done
echo done > runs2/lane-$1.done
