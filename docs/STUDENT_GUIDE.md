# Student Guide

## 0. Git setup (once)

```bash
git clone git@github.com:<you>/bug-hunt-lab.git && cd bug-hunt-lab
git config user.name  "Your Name"          # local to this repo
git config user.email "you@company.com"
git remote add upstream git@github.com:<org>/bug-hunt-lab.git
git checkout -b fix/<your-name>
```

## 1. Reproduce first

Never debug blind. Run the failing test and read the **whole** error:

```bash
python -m pytest tests/test_01_pagination.py -q
```

Ask three questions: *What did I expect? What did I get? Where could they diverge?*

## 2. Debug loop (for every bug)

1. Read the failing test, then guess where the logic lives.
2. Put a breakpoint on the first line of that function.
3. Debug the test (**Pytest: Current File** in Run and Debug).
4. Step through. Inspect variables. Find the first line where reality != expectation.
5. Fix. Re-run the test. Run the full suite (did you break something else?).
6. Commit.

## 3. The six bugs (no spoilers, only hints)

| # | Symptom | Suggested tool |
|---|---|---|
| 1 | Page 1 of the catalogue shows the wrong items | Basic breakpoint + Variables panel |
| 2 | Bob's new cart contains Alice's items | Watch expression, `id()` in Debug Console |
| 3 | 12 items get a 5% discount instead of 10% | Step Over / Step Into |
| 4 | `KeyError: 'kb-100'` | Exception breakpoint, Call Stack, **ipdb post-mortem** |
| 5 | Placing an order changes the customer's cart | Watch `cart.items[0]`, compare `id()` |
| 6 | "Top sellers" are not the top sellers | Debug Console: evaluate expressions on live data |

Hint on ordering: bug #2 can make tests in `test_05` fail for the "wrong"
reason. Bugs can hide other bugs. Fix them one at a time and re-run.

## 4. Submit

```bash
python -m pytest -q                     # all green
git push origin fix/<your-name>
```
Open a Pull Request from your fork to the original repo. In the description
write, for each bug: **root cause** and **how you found it** (which debugger feature).

## 5. Stretch goals

- Add a test for an edge case nobody covered (`paginate` with `page=0`).
- Find a bug that is **not** covered by a test, and write the test first.
