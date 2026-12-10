#!/bin/bash
# gate.sh N SIZES : the kit's checks on work/K326-Ch1-LN.html
export NODE_PATH=/home/claude/.npm-global/lib/node_modules
cd /home/claude/qc; n=$1; S=${2:-1024x768,1277x633}; D=/home/claude/qc/work/K326-Ch1-L$n.html; O=gate/L$n; mkdir -p $O
NL_SIZES=$S timeout 1800 node kit/checks.js $D $(cat text/ids$n.txt) > $O/checks.txt 2>&1
FIT_SIZES=$S timeout 300 node kit/storyfit.js $D > $O/storyfit.txt 2>&1
FIT_SIZES=$S timeout 300 node kit/framefit.js $D > $O/framefit.txt 2>&1
timeout 300 node kit/template/tests/voicecheck.js $D > $O/voice.txt 2>&1
timeout 300 node kit/template/tests/opens.js $D > $O/opens.txt 2>&1
timeout 300 node kit/template/tests/warp.js $D > $O/warp.txt 2>&1
timeout 300 node kit/template/tests/flicker.js $D > $O/flicker.txt 2>&1
timeout 300 node kit/template/tests/comics.js $D > $O/comics.txt 2>&1
timeout 400 node kit/template/tests/present.js $D > $O/present.txt 2>&1
echo done > $O/DONE
