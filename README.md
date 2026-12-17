# 32 Road Networks

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Chenxuan-Xie/makefun-road-networks-38e299b5/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Chenxuan-Xie/makefun-road-networks-38e299b5/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

`main.py` reads the single input file in `$MAKEFUN_INPUT_DIR`
(falling back to `/input`): `T` maps, each with `N M S`, `S` hub
nodes, and `M` one-way roads `u v w`. For each map it writes one line
to the matching `.out` file in `$MAKEFUN_OUTPUT_DIR` (falling back to
`/output`): the number of nodes reachable from any hub and the sum of
their shortest distances.

Method: one multi-source Dijkstra per map over adjacency lists. Roads
are packed into single ints (`(v << 20) | w`) and heap entries into
single ints (`(distance << 13) | node`), and the C heap behind
`heapq` is imported directly as `_heapq`, so the hot loops build no
tuples and compile no extra module. All hubs start at distance 0, so
the initial heap list needs no heapify. A dense map (at most 160
nodes and more roads than node pairs) instead keeps only the
shortest road per pair in a matrix and runs the O(N^2) form of
Dijkstra, scanning matrix entries rather than every parallel road.

Run locally with `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` set to
directories holding one `.in` file, then `python3 main.py`.
