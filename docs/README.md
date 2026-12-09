# math-functions

Pomocné funkce v Pythonu pro matematiku: formátování vstupu (`format.py`, `formatv2.py`) a Gaussova eliminace s tkinter oknem (`gauss.py`).

Tento README popisuje kód řádek po řádku. Čísla řádků odpovídají souborům na větvi, ze které byl README vytvořen. Když soubor změníš, čísla v README se posunou.

## Obsah

1. [Soubory v repozitáři](#soubory-v-repozitáři)
2. [K čemu to je a jak to použít](#k-čemu-to-je-a-jak-to-použít)
3. [formatv2.py řádek po řádku](#formatv2py-řádek-po-řádku)
4. [Příklad krok za krokem](#příklad-krok-za-krokem)
5. [Známá omezení formatv2.py](#známá-omezení-formatv2py)
6. [format.py (původní verze) řádek po řádku](#formatpy-původní-verze-řádek-po-řádku)
7. [gauss.py stručně](#gausspy-stručně)

## Soubory v repozitáři

- `formatv2.py`: funkční parser jedné strany rovnice. Tohle je verze, kterou se vyplatí používat.
- `format.py`: tvůj původní nedokončený kód. Nejde ani naimportovat (IndentationError), viz [popis chyb](#formatpy-původní-verze-řádek-po-řádku). Zůstal tu jako záznam.
- `gauss.py`: Gaussova eliminace, vlastní formátování vstupu a malé tkinter okno. Na `format.py` ani `formatv2.py` zatím není napojený.

## K čemu to je a jak to použít

Cíl: z libovolně napsaného výrazu vytáhnout po jednotlivých blocích (oddělených `+` a `-`) koeficient a proměnné. Výstup se pak dá použít jako řádek matice soustavy rovnic.

Tři funkce za sebou:

```python
from formatv2 import normalize_equation, split_equation_sides, parse_equation_side

text = "6x/3 - x:2 + 4 = 10"
formatted = normalize_equation(text)        # "6x/3-x/2+4=10"
left, right = split_equation_sides(formatted)  # "6x/3-x/2+4", "10"
print(parse_equation_side(left))
# {'coeficients': [1.5], 'variables': ['x'], 'numbers': [4.0]}
```

Význam výstupu `parse_equation_side`:

- `coeficients`: koeficienty u proměnných, stejné pořadí jako `variables`.
- `variables`: názvy proměnných, např. `x`, `x*y`, `x**2`, `/x`, `x/y`.
- `numbers`: bloky bez proměnné (čísla), každý blok jedno číslo i se znaménkem.

Stejné proměnné se sčítají: `6x/3 - x/2` dá `2x - 0.5x = 1.5x`.

## formatv2.py řádek po řádku

### Import a první funkce

- Řádek 1, `import re`: načte modul pro regulární výrazy. Používá se jen u konstanty `TOKEN`.
- Řádek 2: prázdný řádek pro čitelnost.
- Řádek 3: komentář oddělující sekci. Nic nedělá.
- Řádek 4: prázdný řádek.

### normalize_equation (řádky 5 až 10)

Dělá z textu od uživatele text, kterému rozumí Python a zbytek kódu.

- Řádek 5, `def normalize_equation(raw_equation):`: deklarace funkce, parametr je celý text od uživatele.
- Řádek 6, `replace(" ", "")`: odstraní všechny mezery. Z `2x + 3` bude `2x+3`.
- Řádek 7, `replace(":", "/")`: dvojtečka (česky dělení) se změní na lomítko.
- Řádek 8, `replace("^", "**")`: stříška (mocnina) se změní na `**`, což je mocnina v Pythonu.
- Řádek 9, `replace(",", ".")`: desetinná čárka se změní na tečku. Z `1,5` bude `1.5`.
- Řádek 10, `return raw_equation`: vrátí upravený text.

Pořadí nemá vliv, žádné nahrazení nevytváří znak, který by hledalo jiné. Pozor: čárka už nemůže oddělovat více rovnic, protože je to desetinný oddělovač.

### split_equation_sides (řádky 13 až 17)

- Řádek 13: komentář sekce.
- Řádek 15, `def split_equation_sides(formatted_equation):`: deklarace, parametr je už zformátovaný text celé rovnice.
- Řádek 16, `left, right = formatted_equation.split("=")`: rozdělí text na znaku `=` a výsledek rozbalí do dvou proměnných. Když v textu není právě jedno `=`, Python vyhodí `ValueError`.
- Řádek 17, `return left, right`: vrátí levou a pravou stranu jako dva řetězce.

### TOKEN (řádek 22)

`TOKEN = re.compile(r"\d+\.?\d*|\.\d+|[A-Za-z]|\*\*|[*/+-]")`

Zkompilovaný regulární výraz, který rozseká blok na jednotlivé kousky (tokeny). Alternativy se zkoušejí zleva doprava:

- `\d+\.?\d*`: číslo začínající číslicí, volitelně s tečkou a desetinnou částí (`12`, `3.`, `2.5`).
- `\.\d+`: číslo začínající tečkou (`.5`).
- `[A-Za-z]`: jedno písmeno, tedy jedna proměnná. Proto je `xy` ve skutečnosti `x*y`.
- `\*\*`: mocnina. Je před `[*/+-]` schválně, jinak by se `**` rozsekalo na dvě `*`.
- `[*/+-]`: jeden operátor: krát, děleno, plus, mínus.

Cokoliv jiného (například závorky) `findall` tiše přeskočí.

### var_key (řádky 25 až 32)

Vyrobí z `{"x": 1, "y": -1}` jednoznačný název `x/y`. Tím se poznají stejné proměnné v různých blocích.

- Řádek 25, `def var_key(exps):`: parametr je slovník proměnná na exponent.
- Řádek 26: docstring s příklady výstupu.
- Řádek 27, `def one(v, e):`: vnitřní pomocná funkce pro jednu proměnnou.
- Řádek 28, `return v if e == 1 else f"{v}**{e:g}"`: když je exponent 1, vrátí jen písmeno (`x`), jinak `x**2`. Formát `:g` vypíše `2` místo `2.0`.
- Řádek 29: prázdný řádek.
- Řádek 30, `up = [...]`: proměnné s kladným exponentem, seřazené podle abecedy (`sorted`), každá přes `one`. Tyto jdou do čitatele.
- Řádek 31, `down = [...]`: proměnné se záporným exponentem. Posílá se `-e`, takže `one` dostane kladné číslo. Tyto jdou do jmenovatele.
- Řádek 32, `return ...`: čitatel spojený hvězdičkami (`"*".join(up)`), za ním každý jmenovatel s lomítkem. Příklady: `x*y`, `x**2`, `/x` (prázdný čitatel), `x/y`.

### split_blocks (řádky 35 až 54)

Rozdělí stranu na bloky podle `+` a `-`, které opravdu oddělují členy. Vrací seznam dvojic `(znaménko, text bloku)`, kde znaménko je `1` nebo `-1` a text je bez znaménka.

- Řádek 35, `def split_blocks(side):`: parametr je jedna strana rovnice.
- Řádek 36: docstring.
- Řádek 37, `blocks, sign, start = [], 1, 0`: `blocks` je výsledek, `sign` je znaménko právě sbíraného bloku, `start` je index, kde blok začíná.
- Řádek 38, `i = 0`: ukazatel na aktuální znak.
- Řádek 39, `while i < len(side):`: projde celý text.
- Řádek 40, `c = side[i]`: aktuální znak.
- Řádek 41, `if c in "+-" and (i == start or side[i - 1] not in "*/"):`: je to znaménko, které začíná nový blok? Platí, když znak je `+` nebo `-` a zároveň buď je na začátku bloku (`i == start`), nebo předchozí znak není `*` ani `/`. Znaménko hned za `*`, `/` nebo `**` (jako v `2*-3` nebo `x**-1`) tedy blok nerozdělí.
- Řádek 42, `if i > start:`: už máme nějaký text bloku před tímto znaménkem. Na úplném začátku (`i == start`) není co ukládat.
- Řádek 43, `blocks.append((sign, side[start:i]))`: uloží hotový blok s jeho znaménkem.
- Řádek 44, `sign, start = 1, i`: znaménko pro další blok se vynuluje a blok začíná na tomto znaku. Hned se přepíše na řádku 49.
- Řádek 45, `while i < len(side) and side[i] in "+-":`: sebere všechna po sobě jdoucí znaménka (`--`, `+-`).
- Řádek 46, `if side[i] == "-":`: pro každé mínus.
- Řádek 47, `sign = -sign`: otočí znaménko. Dvě mínus tedy dají plus.
- Řádek 48, `i += 1`: posun na další znak.
- Řádek 49, `start = i`: text bloku začíná za všemi znaménky.
- Řádek 50, `continue`: vrátí se na začátek smyčky, aniž by se `i` zvýšilo ještě jednou.
- Řádek 51, `i += 1`: běžný znak (číslo, písmeno, operátor), jen posun.
- Řádek 52, `if start < len(side):`: po skončení smyčky zbyl ještě poslední blok.
- Řádek 53, `blocks.append((sign, side[start:]))`: uloží ho.
- Řádek 54, `return blocks`: vrátí seznam dvojic.

### parse_block (řádky 57 až 98)

Z jednoho bloku bez vnějšího znaménka (např. `6x/3`) spočítá koeficient a slovník proměnných. Čte zleva doprava, násobení bez znaku (`2x`) je násobení.

- Řádek 57, `def parse_block(text):`: parametr je text jednoho bloku.
- Řádky 58 a 59: docstring. Důležité pravidlo: číslo, kterým se dělí, se rovnou započítá do koeficientu. Proměnná, kterou se dělí, sníží exponent.
- Řádek 60, `tokens = TOKEN.findall(text)`: rozseká blok na seznam tokenů, např. `"6x/3"` na `["6", "x", "/", "3"]`.
- Řádek 61, `coef, exps = 1.0, {}`: koeficient začíná na 1, slovník exponentů je prázdný.
- Řádek 62, `op, i = "*", 0`: `op` je operátor, který se použije pro právě čtený činitel (první činitel se násobí). `i` je index aktuálního tokenu.
- Řádek 64, `def signed_number():`: vnitřní funkce, která přečte číslo s případnými znaménky, používá se pro exponent.
- Řádek 65, `nonlocal i`: dovolí vnitřní funkci měnit `i` z vnější funkce.
- Řádek 66, `sign = 1`: znaménko exponentu.
- Řádek 67, `while tokens[i] in "+-":`: dokud je aktuální token znaménko.
- Řádek 68, `sign *= -1 if tokens[i] == "-" else 1`: mínus otočí znaménko, plus ho nechá.
- Řádek 69, `i += 1`: posun za znaménko.
- Řádek 70, `value = float(tokens[i]) * sign`: číslo za znaménky, vynásobené znaménkem.
- Řádek 71, `i += 1`: posun za číslo.
- Řádek 72, `return value`: vrátí exponent jako float.
- Řádek 74, `while i < len(tokens):`: hlavní smyčka, každý průchod zpracuje jednoho činitele (číslo nebo písmeno).
- Řádek 75, `sign = 1`: znaménko činitele, např. v `2*-x`.
- Řádky 76 až 78: stejné čtení znamének jako výše, ale přímo v hlavní smyčce.
- Řádek 79, `atom = tokens[i]`: samotný činitel, číslo nebo písmeno.
- Řádek 80, `i += 1`: posun za něj.
- Řádek 81, `power = 1.0`: výchozí mocnina.
- Řádek 82, `if i < len(tokens) and tokens[i] == "**":`: následuje mocnina?
- Řádek 83, `i += 1`: přeskočí `**`.
- Řádek 84, `power = signed_number()`: přečte exponent, může být záporný (`x**-1`).
- Řádek 86, `if atom.isalpha():`: činitel je proměnná.
- Řádek 87, `exps[atom] = exps.get(atom, 0) + (power if op == "*" else -power)`: přičte mocninu k exponentu proměnné. Při násobení `+power`, při dělení `-power`. Proto `x/y` dá `y: -1` a `x*x` dá `x: 2`.
- Řádek 88, `coef *= sign`: znaménko před proměnnou se přenese do koeficientu.
- Řádek 89, `else:`: činitel je číslo.
- Řádek 90, `value = float(atom) ** power * sign`: číslo umocněné na mocninu a vynásobené znaménkem.
- Řádek 91, `coef = coef * value if op == "*" else coef / value`: násobí nebo dělí koeficient. Dělení číslem se tedy vždy rovnou spočítá, `6x/3` dá koeficient 2.
- Řádek 93, `op = "*"`: výchozí operátor pro další činitel. Když mezi činiteli nic není (`2x`), je to násobení.
- Řádek 94, `if i < len(tokens) and tokens[i] in ("*", "/"):`: následuje explicitní operátor?
- Řádek 95, `op = tokens[i]`: zapamatuje si ho pro další činitel.
- Řádek 96, `i += 1`: přeskočí operátor.
- Řádek 98, `return coef, {v: e for v, e in exps.items() if e != 0}`: vrátí koeficient a exponenty bez nul. Díky tomu `x/x` zmizí a blok se bude brát jako číslo.

### parse_equation_side (řádky 101 až 120)

Hlavní funkce. Spojí vše dohromady a sloučí stejné proměnné.

- Řádek 101, `def parse_equation_side(side):`: parametr je jedna zformátovaná strana rovnice.
- Řádky 102 a 103: docstring.
- Řádek 104, `terms = {}`: slovník název proměnné na součet koeficientů.
- Řádek 105, `numbers = []`: seznam bloků bez proměnné.
- Řádek 107, `for sign, block in split_blocks(side):`: smyčka přes bloky a jejich znaménka.
- Řádek 108, `coef, exps = parse_block(block)`: koeficient a proměnné bloku.
- Řádek 109, `coef *= sign`: vnější znaménko bloku (to, které stálo mezi bloky) se přidá ke koeficientu.
- Řádek 110, `if exps:`: blok má alespoň jednu proměnnou.
- Řádek 111, `key = var_key(exps)`: název proměnné.
- Řádek 112, `terms[key] = terms.get(key, 0.0) + coef`: přičte koeficient k dosavadní hodnotě, nebo začne od 0. Takto se sloučí stejné členy.
- Řádek 113, `else:`: blok bez proměnné.
- Řádek 114, `numbers.append(coef)`: uloží číslo.
- Řádky 116 až 120, `return {...}`: slovník se třemi položkami. `coeficients` a `variables` jsou seznamy se stejným pořadím (`dict` si pamatuje pořadí vkládání), `numbers` jsou čísla.

## Příklad krok za krokem

Vstup: `6x/3 - x:2 + 4`

1. `normalize_equation` dá `6x/3-x/2+4`.
2. `split_blocks` dá `[(1, "6x/3"), (-1, "x/2"), (1, "4")]`.
3. Blok `6x/3`: tokeny `6`, `x`, `/`, `3`. Číslo 6 dá koeficient 6. Proměnná `x` dá exponent 1. Za ní je `/`, takže číslo 3 dělí a koeficient je 2. Výsledek `(2.0, {x: 1})`.
4. Blok `x/2`: koeficient 1, `x` exponent 1, dělení dvěma dá `0.5`. Po vynásobení znaménkem bloku `-0.5`.
5. Blok `4`: `(4.0, {})`, nemá proměnnou, jde do `numbers`.
6. `terms["x"] = 2.0 + (-0.5) = 1.5`.

Výsledek: `{'coeficients': [1.5], 'variables': ['x'], 'numbers': [4.0]}`

Další příklady:

- `6/x + x/y` dá koeficienty `[6.0, 1.0]` a proměnné `['/x', 'x/y']`.
- `2*-3x + x**-1` dá koeficienty `[-6.0, 1.0]` a proměnné `['x', '/x']`.
- `xy/2z` dá `0.5` a `x*y*z`, protože se čte zleva doprava: `(x*y/2)*z`.

## Známá omezení formatv2.py

- Závorky nejsou podporované. Regulární výraz je ignoruje, takže výsledek bude špatně a bez chyby.
- Každé písmeno je samostatná proměnná. Víceznakové názvy jako `ab` se čtou jako `a*b`, na rozdíl od `gauss.py`, kde jsou povolené.
- Dělení se čte zleva doprava: `6/2x` je `(6/2)*x`, ne `6/(2x)`.
- Výraz končící operátorem nebo znaménkem (`2x*`) skončí chybou `IndexError`.
- Dělení nulou (`x/0`) vyhodí `ZeroDivisionError`.
- Mocnina čísla se spočítá hned (`2**3` je `8`). Mocnina proměnné jde do exponentu.
- Čárka je desetinný oddělovač, nelze jí oddělovat více rovnic.

## format.py (původní verze) řádek po řádku

Tohle je tvůj původní kód. Kvůli `IndentationError` na řádcích 70 až 72 (a dalším `SyntaxError` na řádcích 72 a 81) se nedá spustit ani naimportovat. Funkce `normalize_equation` a `split_equation_sides` jsou správně a jsou stejné jako ve `formatv2.py`, takže jsou popsané jen stručně.

### Řádky 1 až 5

Čtyři prázdné řádky a komentář sekce.

### normalize_equation (řádky 7 až 12) a split_equation_sides (řádky 17 až 19)

Totéž co ve `formatv2.py`, viz výše. Jediný rozdíl: ve verzi na GitHubu před touto změnou se druhá funkce jmenovala `func_data`, což kolidovalo s funkcí níže.

### parse_equation_side (řádky 24 až 112)

Funkce nikdy nedoběhne. U každého bloku je napsáno, co dělá, a co je špatně.

- Řádek 24, `def parse_equation_side(side):` a řádek 25 docstring: deklarace a popis.
- Řádek 26, `data = {...}`: výsledek se třemi seznamy `coeficients`, `variables`, `numbers`. To je dobrý nápad a `formatv2.py` zachovává stejný tvar.
- Řádek 27, `coef = {"part": [[]], "vars": [[]]}`: pracovní struktura. Obsahuje jen jeden prázdný seznam, takže zápis na `[n]` pro druhý a další blok skončí `IndexError`.
- Řádky 29 a 30: komentář, co má následující smyčka dělat.
- Řádek 31, `for n, element in enumerate(side.split("+", "-")):`: chyba. `split` bere jeden oddělovač, druhý parametr je maximální počet dělení, a `"-"` není číslo, takže `TypeError`. Navíc `split` znaménka zahodí.
- Řádek 32, `coef["part"][n] = element.split("")`: chyba. Prázdný oddělovač je `ValueError`. Na rozdělení na znaky stačí `list(element)`.
- Řádek 34, `for var in element.split(""):`: stejná chyba. Smyčka navíc `var` nikde nepoužívá.
- Řádek 35, `if element.isalpha():`: chyba. Testuje celý blok místo znaku `var`. Blok `2x` není celý písmena, takže se nic nenajde.
- Řádek 36, `coef["vars"][n].append(element)`: přidal by celý blok místo písmene.
- Řádky 39 až 42: komentář k plánu: jedna proměnná se spočítá, více proměnných se řeší zvlášť, dělení se ukládá do poddatové struktury.
- Řádek 44, `pairs_after_muldiv = {}`: výsledek, slovník proměnná na koeficient. Správná myšlenka, jako `terms` ve `formatv2.py`.
- Řádek 46, `div_var = False`: příznak, že se právě dělí.
- Řádek 47, `for i in range(len(coef["part"])):`: smyčka přes bloky.
- Řádek 48, `if len(coef["vars"][i]) <= 1:`: řeší jen bloky s nejvýše jednou proměnnou. Bloky s více proměnnými končí v `else: pass` na řádku 102 a zahodí se.
- Řádek 49, `numbers = {"div_mul": {"num1": [], "sign": [], "num2": []}}`: pracovní struktura pro první číslo, operátor a druhé číslo.
- Řádek 50, `num_switch = False`: příznak, že se sbírá druhé číslo.
- Řádek 52, `for n in coef["part"][i]:`: smyčka přes znaky bloku.
- Řádek 53, `div_count = 0`: počítadlo dělení, nulované při každém znaku, takže nikdy nepočítá.
- Řádky 54 až 58: číslice a tečka se přidávají do `num1` nebo `num2` podle příznaku. Tahle část je v pořádku.
- Řádek 61, `if numbers["div_mul"]["num2"].join('') == '':`: chyba. `join` je metoda řetězce, ne seznamu. Správně `''.join(seznam)`.
- Řádky 62 a 63: ukládají aktuální znak jako operátor a přepnou na druhé číslo. Podmínka platí při každém znaku, dokud `num2` není vyplněné, takže se operátor přepisuje i číslicemi.
- Řádek 65, `elif numbers["div_mul"]["sign"] == '/':`: větev dělení. Operátor je ale seznam (řádek 49), porovnání se řetězcem je vždy nepravda, dokud se nepřepíše.
- Řádky 66 až 69: pokus zjistit, jestli se u dělení vyskytuje proměnná. `coef["part"][i]` je seznam a seznamy nemají `split`, takže `AttributeError`.
- Řádek 70: chyba. Klíč `numbers["num1"]` neexistuje, má být `numbers["div_mul"]["num1"]`. Zároveň `if` nemá tělo a řádek 72 je zarovnaný jako mimo něj, což je `IndentationError` (Python hlásí řádek 72). Kvůli tomu nejde soubor naimportovat.
- Řádky 72 a 81: chyba. `float(...) /= ...` a `float(...) *= ...` přiřazují do výsledku volání funkce, což je `SyntaxError`. Výsledek se musí uložit do proměnné.
- Řádky 73 až 78 a 82 až 86: po výpočtu uloží nový operátor a nastaví `div_var`. Logika je dobrá, jen duplicitní.
- Řádek 89, `if div_var == True:` a řádek 90 `if n.isalpha():`: má označit proměnnou, kterou se dělí.
- Řádek 91, `coef["vars"][i][coef["vars"][i].index()] = f"/{n}"`: chyba. `index()` bez argumentu je `TypeError`. Nápad s názvem `/x` ale převzal `formatv2.py`.
- Řádky 94 až 95: komentář, že se výsledek uloží do výsledného slovníku.
- Řádek 97, `if coef["vars"][i] == '':`: chyba. `coef["vars"][i]` je seznam, nikdy se nerovná řetězci. Správně `not coef["vars"][i]`.
- Řádek 98: opět `.join` na seznamu.
- Řádek 100, `pairs_after_muldiv[coef["vars"][i]] = ...`: chyba. Seznam nemůže být klíčem slovníku (`TypeError: unhashable type`). Chybí také `numbers["div_mul"]`, a přiřazení přepíše starší člen místo sčítání.
- Řádky 102 a 103, `else: pass`: bloky s více proměnnými se přeskočí, což je právě ta funkce, která chyběla.
- Řádky 109 a 110: `.values()` a `.keys()` vrací pohledy, ne seznamy. Správně `list(...)`.
- Řádek 112, `return data`: vrátí výsledek.

Shrnutí: nápad (slovník koeficientů a proměnných, názvy dělení jako `/x`, čísla zvlášť) je dobrý a `formatv2.py` ho dotahuje. Chyby jsou v práci s řetězci a seznamy v Pythonu, ne v logice.

## gauss.py stručně

- `gauss(A, b)` (řádky 3 až 23): Gaussova eliminace s výběrem hlavního prvku. Sestaví rozšířenou matici (řádek 6), pro každý sloupec najde řádek s největší absolutní hodnotou (řádek 9), při nule vyhodí `ValueError` (řádky 10 a 11), prohodí řádky (řádek 12), vynuluje hodnoty pod hlavním prvkem (řádky 14 až 17) a zpětnou substitucí spočítá výsledky (řádky 19 až 22).
- `formatting(user_k)` (řádky 26 až 73): vlastní parser. Rozdělí vstup podle `;` na rovnice, pravou stranu vezme jako číslo, levou čte po mezerách oddělené tokeny. Na rozdíl od `formatv2.py` neumí dělení ani mocniny a vyžaduje mezery kolem `+` a `-`.
- Řádky 76 až 79: načte vstup, naformátuje ho a vytiskne řešení.
