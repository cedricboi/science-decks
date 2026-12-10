#!/bin/bash
export NODE_PATH=/home/claude/.npm-global/lib/node_modules; cd /home/claude/qc
while read n mode rep; do timeout 900 node tools/run.js work/K326-Ch1-L$n.html tools/cfg$n.json --webkit --size 1024x768 $mode > wk/L$n-$rep.json 2>wk/L$n-$rep.err; done
