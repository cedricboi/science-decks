#!/bin/bash
export NODE_PATH=/home/claude/.npm-global/lib/node_modules; cd /home/claude/qc
while read n sz; do timeout 900 node tools/run.js work/K326-Ch1-L$n.html tools/cfg$n.json --size $sz $EXTRA > runs/L$n-$sz$TAG.json 2>runs/L$n-$sz$TAG.err; done
