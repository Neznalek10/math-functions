# mathfunctions

Solver for systems of linear equations. Input is text (`2x + y = 5; x - y = 1`), output is the value of each variable.

## Running

```
python3 main.py                                          # asks for equations
python3 -m unittest discover -s tests -p "test_*.py" -v  # tests
```

Always run from the project root, otherwise `solver` cannot be found.

## Structure

```
mathfunctions/
├── main.py                  the only entry point (command line)
├── solver/                  core, no input() and no UI
│   ├── preprocessing/       text -> text
│   │   ├── formatter.py       ExpressionFormatter: spaces, ":", "^", ","
│   │   └── classifier.py      ExpressionClassifier: equation / inequality / not_equation
│   ├── parsing/             text -> data
│   │   └── equation_parser.py EquationParser: sides, terms, coefficients, exponents
│   ├── algebra/             data -> data, queries over the data
│   │   ├── side_equation.py   OneSideEquation: moves both sides into one
│   │   ├── equation_type.py   EquationType: is it linear? variables? common factor?
│   │   └── factoring.py       Factoring: pulls out a common factor
│   ├── methods/             solving methods
│   │   └── gauss.py           gauss(A, b)
│   └── pipeline/            ties the layers together
│       ├── expression.py      Expression: one equation, from text to merged dictionary
│       ├── linear_equations.py LinearEquations: decisions for a linear equation
│       └── system.py          ExpressionLooping: the whole system, matrices A and b
├── tests/                   unittest
├── legacy/                  old version, unused
└── docs/                    documentation (Czech)
```

## Rules

1. **Dependencies only point downward:** `pipeline` may import `algebra`, `parsing`, `preprocessing` and `methods`, never the other way round. This keeps every layer testable on its own.
2. **The core (`solver/`) prints nothing and asks nothing.** It returns data or raises an exception. Output and prompts belong in `main.py` or a UI. (Currently violated by `print` calls in `pipeline/expression.py` and `pipeline/system.py`.)
3. **The contract between layers is the equation dictionary:** `numbers`, `variables`, `coeficients`, `exponents`. The lists `variables`, `coeficients` and `exponents` have the same length and order; index `i` is one term.

## Where to put new things

| I want | Where |
|---|---|
| another method (quadratic equation) | `solver/methods/quadratic.py`, method selection in `solver/pipeline/` |
| a human-readable solution walkthrough | `solver/reporting/steps.py`: a `Steps` object that the layers fill with lines like "moved number 3 to the right side"; `solver/reporting/render.py` turns it into text or HTML |
| history | `solver/storage/history.py`: stores input, result, steps and time (JSON file or SQLite). Called by `main.py` or a UI, not by the math code |
| a single entry point for UIs | `solver/api.py`: one function `solve(text) -> Result` (status, values, steps). Every UI calls only this |
| a tkinter window | `ui/tk_app.py` calls `solver.api.solve` |
| a web page | `web/index.html` and `web/app.js` call a small HTTP API (`web/server.py`, Flask or FastAPI), which calls `solver.api.solve` internally and returns JSON. JavaScript cannot call Python directly |

`ui/`, `web/`, `reporting/` and `storage/` do not exist yet. Create them when needed.
