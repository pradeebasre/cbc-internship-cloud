# Build it yourself: Count per region

The cloud team asks you for one function. Nobody gives you the code: you write it, and GitHub checks it for you.

## The task

For every region, count the servers whose cpu is at least t. Return a list of [region, count] pairs, only for a region that has at least one. Biggest count first; when two counts are equal, the region that comes first from A to Z goes first.

## Your function

Write `count_at_least(rows, t)` in `solo/solve.py`. Each row is a dict with `id`, `cat` (the region) and `num` (the cpu). `load_rows()` in `solo/rows.py` reads your own data file `solo/data.csv` (48 servers).

## Rules

- An empty list gives `[]`.
- t that is not a whole number, or smaller than 0: raise ValueError.
- Never change the list you get (sort a copy).
- Only the standard library. No AI-written code: you explain your code to your trainer / mentor in a review call.

## A small example (the first 8 rows, t = 34)

| id | region | cpu |
|---|---|---|
| 138 | eu-west | 56 |
| 139 | us-east | 46 |
| 141 | us-east | 91 |
| 142 | ap-east | 72 |
| 144 | ap-east | 12 |
| 146 | ap-south | 40 |
| 149 | eu-west | 81 |
| 152 | us-east | 13 |

Answer: `[["eu-west",2],["us-east",2],["ap-east",1],["ap-south",1]]`

## The 6 checks

1-3. Your answer for 3 cases made for you (t = 34, 29, 51 on the first half)
4. An empty list gives []
5. A bad t is refused
6. The rows you got are unchanged

Push to main: the Actions tab runs `solo` and shows Check 1 to Check 6. When all 6 are green, press **Check my 6 checks** in your classroom.

Do not change `solo/test_solo.py`, `solo/rows.py`, `solo/data.csv` or `.github/workflows/solo.yml`: the Check button compares them.
