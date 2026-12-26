#!/bin/bash
# alle vaste beelden naar renders/, twee tegelijk
cd "$(dirname "$0")"; printf '%s\n' "geheel 272,33 -.05 1150x1500" "oprit 215,36 -.05 1300x1300" "voorkant 190,34 -.05 1200x1400" "achterkant 150,34 -.05 1200x1400" "poort 222,38 -.05 1400x1200" "baard 205,38 -.05 1400x1100" "kap 275,36 -.05 1400x1200" "wieken 195,36 -.05 1200x1300" "staart 195,38 -.05 1100x1500" "romp 228,36 -.05 1100x1400" "lucht 275,38 -.1 1400x1300" |
xargs -P 3 -L 1 sh -c './render.sh --camera $0 --zon $1 --licht=$2 --formaat $3 --samples ${SAMPLES:-72} >/dev/null 2>&1 && echo $0'
