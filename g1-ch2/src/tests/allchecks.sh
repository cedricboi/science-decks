# All the gold-standard checks on one built deck. Usage: sh allchecks.sh build/G1-Ch2-L1.html
D=$(readlink -f $1); K=/home/claude/kit; T=$K/template/tests; G=/home/claude/g1c2
export NODE_PATH=/opt/npm-tools/node_modules PLAYWRIGHT=/opt/npm-tools/node_modules/playwright CHROME=/usr/bin/google-chrome
IDS=$(timeout 60 node -e "const s=require('fs').readFileSync('$D','utf8');const m=s.match(/<main[\s\S]*?<\/main>/)[0];console.log([...m.matchAll(/<section[^>]*\bid=\"([^\"]+)\"/g)].map(x=>x[1]).join(' '))")
echo "== checks.js"; timeout 900 node $K/checks.js $D $IDS sx-contents 2>&1 | grep -E "AT STANDARD|NOT|FAIL|fail|gap|under|error" | head -30
echo "== voicecheck"; timeout 300 node $T/voicecheck.js $D 2>&1 | tail -25
echo "== storyfit"; timeout 300 node $K/storyfit.js $D 2>&1 | tail -4
echo "== photofit"; timeout 1500 node $G/tests/photofit.js $D $IDS 2>&1 | tail -6
echo "== framefit"; timeout 1500 node $G/tests/framefit.js $D 2>&1 | tail -8
echo "== flicker"; timeout 400 node $T/flicker.js $D 2>&1 | tail -3
echo "== present"; timeout 400 node $T/present.js $D /tmp/present 2>&1 | tail -3
echo "== opens"; timeout 200 node $T/opens.js $D 2>&1 | tail -4
echo "== comics"; timeout 300 node $T/comics.js $D 2>&1 | tail -4
echo "== warp"; timeout 200 node $T/warp.js $D 2>&1 | tail -3
