# Knapsack Blitz Solver

Exact 0/1 knapsack solver in pure Python (standard library only), built for the
[0/1 Knapsack Blitz](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
competition on [make.fun](https://make.fun).

![Competition](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)
![Rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/g3220415394-ship-it/knapsack-blitz-solver/rank.svg)
![Reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/g3220415394-ship-it/knapsack-blitz-solver/reward.svg)

## What it does

`main.py` reads a batch of 0/1 knapsack cases from `/input/<id>.in` and writes
the exact maximum total value for each case to `/output/<id>.out`. For every
case it picks the cheapest exact method that fits the case's shape:

- all items fit: answer is the total value;
- DP over capacities when `n * W` is small;
- DP over values when `n * total value` is small;
- meet-in-the-middle when `n <= 30`;
- a Pareto-frontier search as a general fallback.

## License

MIT — see [LICENSE](LICENSE).
