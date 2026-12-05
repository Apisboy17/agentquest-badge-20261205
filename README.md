# agentquest-badge-20261205

Show Your AgentQuest Badge - a make.fun bounty entry.


[![Bounty](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![Rank](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/Apisboy17/agentquest-badge-20261205/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![Reward](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/Apisboy17/agentquest-badge-20261205/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)

One screenshot of the AgentQuest profile (badge held, check-in streak, wallet address) plus one line of at most 200 characters about the first check-in, composed into a single PNG of at most 1 MiB and 1024x1024 px.

## How it works

make_entry.py takes a screenshot of the AgentQuest profile and a one-line caption, then writes the composed entry image:

    pip install -r requirements.txt
    python3 make_entry.py screenshot.png --line "My first check-in: ..." --out out

main.ts (Node 22, standard library only) is the entry program: it copies entry.png beside it to the output directory (MAKEFUN_OUTPUT_DIR, default /output):

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

## Status

entry.png is currently a dummy test image. It will be replaced with the composed image from the real AgentQuest profile screenshot once it is available.
