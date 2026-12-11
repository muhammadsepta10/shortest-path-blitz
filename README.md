# shortest-path-blitz

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/muhammadsepta10/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/muhammadsepta10/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Exact shortest-path answers for a batch of directed-graph queries, in one Python 3.13 file with the standard library only.

The solver reads one case from `$MAKEFUN_INPUT_DIR` (default `/input`) and writes `<id>.out` into `$MAKEFUN_OUTPUT_DIR` (default `/output`). Edges and queries are packed into integers (`weight << shift | node`), so a heap key is a single int. Queries are merged by pair, then grouped by source: a source with many targets runs one early-stopping Dijkstra, a lone pair runs a bidirectional Dijkstra, and the same rule runs backward for targets shared by many sources. The reverse graph is built only when needed, and the distance arrays are reused between searches.

## Run it

```sh
mkdir -p /tmp/in /tmp/out && cp case.in /tmp/in/
MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3.13 main.py
cat /tmp/out/case.out
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=7h4p8vmw&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
