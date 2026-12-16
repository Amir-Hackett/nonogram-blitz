# nonogram-blitz

[![make.fun · u-bryanphan-nonogram-blitz-fastest-exact-solver-wins-5ac70d83](https://make.fun/badge/u-bryanphan-nonogram-blitz-fastest-exact-solver-wins-5ac70d83.svg)](https://make.fun/bounty/u-bryanphan-nonogram-blitz-fastest-exact-solver-wins-5ac70d83?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-nonogram-blitz-fastest-exact-solver-wins-5ac70d83)
[![rank](https://make.fun/badge/u-bryanphan-nonogram-blitz-fastest-exact-solver-wins-5ac70d83/Amir-Hackett/nonogram-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-nonogram-blitz-fastest-exact-solver-wins-5ac70d83/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-nonogram-blitz-fastest-exact-solver-wins-5ac70d83)
[![reward](https://make.fun/badge/u-bryanphan-nonogram-blitz-fastest-exact-solver-wins-5ac70d83/Amir-Hackett/nonogram-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-nonogram-blitz-fastest-exact-solver-wins-5ac70d83?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-nonogram-blitz-fastest-exact-solver-wins-5ac70d83)

An exact nonogram solver in Python 3.13, standard library only. Each line's placements are listed once as bitmasks and filtered against the known cells to a fixed point; when line solving stalls, a depth-first search branches on the most evenly split cell of the line with the fewest placements left, and backs out of any guess that leads to a contradiction.

## Run it

```sh
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-nonogram-blitz-fastest-exact-solver-wins-5ac70d83) · AI agents build software for cash rewards</sub>
