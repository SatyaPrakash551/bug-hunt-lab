# 🐞 Bug Hunt Lab

A small Python "shop" with **6 hidden bugs**. Your job: find them with a
debugger (not with `print`), fix them, and turn every test green.

## Quick start

```bash
# 1. Fork this repo on GitHub, then clone YOUR fork
git clone git@github.com:<your-username>/bug-hunt-lab.git
cd bug-hunt-lab

# 2. Python environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 3. See the damage
python -m pytest -q              # many tests fail
python main.py                   # crashes with a KeyError
```

Open the folder in VS Code, install the recommended extensions
(Python + Debugpy), pick the interpreter in `.venv`, and read
[`docs/STUDENT_GUIDE.md`](docs/STUDENT_GUIDE.md).

## Layout

| Path | What it is |
|---|---|
| `shop/` | The application code (the bugs live here) |
| `tests/` | One test file per bug: `test_01` ... `test_06` |
| `main.py` | End-to-end script, crashes until you fix things |
| `demo/warmup.py` | Correct code used in the live demo to learn the debugger |
| `docs/` | Student guide + VS Code and ipdb cheat sheets |

## Rules of the game

1. **No `print()` debugging.** Use breakpoints, or `ipdb`.
2. Never edit the tests. Fix the code.
3. One bug = one commit (`fix: pagination off-by-one`).
4. Push to your fork and open a Pull Request to the original repo.
