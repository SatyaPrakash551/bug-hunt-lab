# VS Code Debugging Cheat Sheet

## Setup
1. Install **Python** and **Debugpy** extensions.
2. `Ctrl+Shift+P` -> *Python: Select Interpreter* -> choose `.venv`.
3. Open **Run and Debug** (`Ctrl+Shift+D`). Configs come from `.vscode/launch.json`.

## Keys
| Action | Windows/Linux | Mac |
|---|---|---|
| Start / Continue | F5 | F5 |
| Step Over | F10 | F10 |
| Step Into | F11 | F11 |
| Step Out | Shift+F11 | Shift+F11 |
| Restart | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| Stop | Shift+F5 | Shift+F5 |
| Toggle breakpoint | F9 | F9 |

## The panels
- **Variables**: locals/globals at the current line. Expand dicts and objects.
- **Watch**: expressions re-evaluated at every stop (`len(items)`, `cart.items[0]`, `id(cart.items)`).
- **Call Stack**: how we got here. Click a frame to inspect its variables.
- **Breakpoints**: toggle, edit conditions, enable *Raised / Uncaught Exceptions*.
- **Debug Console**: a live Python REPL in the paused frame. Evaluate and call functions.

## Breakpoint types (right-click the gutter dot)
- **Conditional**: `qty == 12` or `sku == "kb-100"`. Stops only when true.
- **Hit count**: `> 3` stops after 3 hits.
- **Logpoint**: prints `qty={qty}` without stopping, without editing code.
- **Exception breakpoint**: stops where the error is raised, not where it crashes.

## Remember
- `justMyCode: true` skips library code. Set to `false` to step into libraries.
- Debug a failing test: *Pytest: Current File* config, or the beaker icon -> *Debug Test*.
