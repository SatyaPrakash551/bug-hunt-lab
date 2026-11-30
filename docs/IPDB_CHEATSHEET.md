# ipdb Cheat Sheet

ipdb = `pdb` + IPython (tab completion, colours, nicer tracebacks).

## Install and use
```bash
pip install ipdb
```
Three ways to enter it:

```python
# 1. In code (Python 3.7+): drop this where you want to stop
breakpoint()                 # uses pdb by default
```
```bash
# make breakpoint() use ipdb
export PYTHONBREAKPOINT=ipdb.set_trace          # PowerShell: $env:PYTHONBREAKPOINT="ipdb.set_trace"
python main.py

# 2. Run a script under the debugger from line 1
python -m ipdb main.py

# 3. Post-mortem: drop into the debugger AT the crash
python -m ipdb -c continue main.py
pytest --pdb                  # stop in pdb at every failing test
```

## Commands
| Cmd | Meaning |
|---|---|
| `n` | next line (step over) |
| `s` | step into |
| `r` | run until the current function returns (step out) |
| `c` | continue to next breakpoint |
| `l` / `ll` | list code around here / whole function |
| `p x` / `pp x` | print / pretty-print |
| `w` | where: print the call stack |
| `u` / `d` | move up / down the stack |
| `b 25` | breakpoint at line 25 (`b shop/cart.py:10` for a file) |
| `b 25, qty == 12` | conditional breakpoint |
| `cl` | clear breakpoints |
| `a` | print args of the current function |
| `!stmt` | run any Python statement (`!x = 5`) |
| `q` | quit |

Tip: any line that isn't a command is evaluated as Python.

## VS Code vs ipdb: when to use which
| Situation | Pick |
|---|---|
| Local development, want to see everything | VS Code |
| SSH / Docker / server with no GUI | ipdb |
| Crash in production-like run, want to inspect at the exception | ipdb post-mortem |
| Quick look at one value | ipdb |
| Complex object trees, watch several values | VS Code |
