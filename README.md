# mathfunctions

Řešič soustav lineárních rovnic. Vstup je text (`2x + y = 5; x - y = 1`), výstup jsou hodnoty proměnných.

## Spuštění

```
python3 main.py                                          # zeptá se na rovnice
python3 -m unittest discover -s tests -p "test_*.py" -v  # testy
```

Spouštěj vždy z kořene projektu, jinak se `solver` nenajde.

## Struktura

```
mathfunctions/
├── main.py                  jediný spouštěcí soubor (příkazová řádka)
├── solver/                  jádro, žádný input() ani UI
│   ├── preprocessing/       text -> text
│   │   ├── formatter.py       ExpressionFormatter: mezery, ":" , "^", ","
│   │   └── classifier.py      ExpressionClassifier: equation / inequality / not_equation
│   ├── parsing/             text -> data
│   │   └── equation_parser.py EquationParser: strany, členy, koeficienty, exponenty
│   ├── algebra/             data -> data, dotazy nad daty
│   │   ├── side_equation.py   OneSideEquation: obě strany na jednu
│   │   ├── equation_type.py   EquationType: je lineární? proměnné? společný činitel?
│   │   └── factoring.py       Factoring: vytažení společného činitele
│   ├── methods/             výpočetní metody
│   │   └── gauss.py           gauss(A, b)
│   └── pipeline/            spojuje vrstvy do celku
│       ├── expression.py      Expression: jedna rovnice od textu po slitý slovník
│       ├── linear_equations.py LinearEquations: rozhodnutí pro lineární rovnici
│       └── system.py          ExpressionLooping: celá soustava, matice A a b
├── tests/                   unittest
├── legacy/                  stará verze, nepoužívá se
└── docs/                    dokumentace
```

## Pravidla

1. **Směr závislostí je jen shora dolů:** `pipeline` smí importovat `algebra`, `parsing`, `preprocessing` a `methods`, nikdy naopak. Díky tomu se dá každá vrstva testovat sama.
2. **Jádro (`solver/`) nic nevypisuje a na nic se neptá.** Vrací data nebo vyhazuje výjimku. Výpis a dotazy patří do `main.py` nebo do UI. (Zatím porušují `print` v `pipeline/expression.py` a `pipeline/system.py`.)
3. **Smlouva mezi vrstvami je slovník rovnice:** `numbers`, `variables`, `coeficients`, `exponents`. Seznamy `variables`, `coeficients`, `exponents` mají stejnou délku a pořadí, index `i` je jeden člen.

## Kam psát další věci

| Chci | Kam |
|---|---|
| další metodu (kvadratická rovnice) | `solver/methods/quadratic.py`, volba metody v `solver/pipeline/` |
| postup řešení pro člověka | `solver/reporting/steps.py`: objekt `Steps`, který vrstvy plní řádky jako "převedeno číslo 3 na pravou stranu"; `solver/reporting/render.py` ho převede na text nebo HTML |
| historii | `solver/storage/history.py`: ukládá vstup, výsledek, kroky a čas (JSON soubor nebo SQLite). Volá ho `main.py` nebo UI, ne matematický kód |
| jednotný vstup pro UI | `solver/api.py`: jedna funkce `solve(text) -> Result` (stav, hodnoty, kroky). Všechna UI volají jen ji |
| okno v tkinteru | `ui/tk_app.py` volá `solver.api.solve` |
| webovou stránku | `web/index.html` a `web/app.js` volají přes HTTP malé API (`web/server.py`, Flask nebo FastAPI), které uvnitř zavolá `solver.api.solve` a vrátí JSON. JavaScript nemůže volat Python přímo |

`ui/`, `web/`, `reporting/` a `storage/` zatím neexistují, vzniknou, až je budeš potřebovat.
