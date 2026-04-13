# First, Follow y Tabla LL(1)

Implementación en Python del cálculo de FIRST, FOLLOW y la tabla de análisis sintáctico predictivo LL(1).

## Video

https://youtu.be/LE_UVirfvv8

---

## Explicación

### Arquitectura

El proyecto está dividido en 4 módulos:

- **`grammar.py`** — Define la clase `Grammar`. Almacena las producciones como un diccionario `no-terminal → lista de alternativas`. El método `from_text` parsea una gramática desde texto plano (`NT -> sym1 sym2 | sym3 | ε`) y `finalize()` infiere automáticamente los terminales.

- **`first_follow.py`** — Clase `FirstFollowCalculator`. Calcula FIRST y FOLLOW mediante **iteración de punto fijo**: aplica las reglas repetidamente hasta que los conjuntos no cambien. `first_of_sequence` maneja la propagación de ε a través de una cadena de símbolos.

- **`parsing_table.py`** — Clase `ParsingTable`. Construye la tabla LL(1) aplicando dos reglas por cada producción `A → α`:
  1. Si `a ∈ FIRST(α)` → coloca `A→α` en `M[A, a]`
  2. Si `ε ∈ FIRST(α)` → coloca `A→α` en `M[A, b]` para cada `b ∈ FOLLOW(A)`

  Si alguna celda recibe más de una producción, reporta el conflicto y la gramática no es LL(1).

- **`main.py`** — Punto de entrada. Corre las 3 gramáticas predefinidas y ofrece un modo interactivo para ingresar cualquier gramática.

### Gramáticas probadas

**Gramática 1 — Expresiones Aritméticas** (vista en clase)
```
E  -> T E'
E' -> + T E' | ε
T  -> F T'
T' -> * F T' | ε
F  -> ( E ) | id
```
Es LL(1). Cada celda tiene máximo una producción. FIRST y FOLLOW son disjuntos en todos los casos con ε.

**Gramática 2 — If-Then-Else (Dangling Else)**
```
S  -> i E t S S' | a
S' -> e S | ε
E  -> b
```
No es LL(1). Conflicto en `M[S', e]`: como `e ∈ FIRST(S')` y `e ∈ FOLLOW(S')` al mismo tiempo, el parser no puede decidir si consumir el `else` o ignorarlo. Este es el clásico problema del dangling else.

**Gramática 3 — Declaraciones de Variables**
```
D  -> T id L
L  -> , id L | ε
T  -> int | float | bool
```
Es LL(1). Aunque `L` tiene una ε-producción, `FIRST(L) = {,}` y `FOLLOW(L) = {$}` son disjuntos, por lo que no hay conflicto.

---

## Uso

```bash
python main.py                    # corre las 3 gramáticas + modo interactivo
python main.py --only-predefined  # solo las 3 gramáticas predefinidas
```

Formato de entrada: `NT -> sym1 sym2 | sym3 | ε`  
El primer no-terminal declarado es el símbolo inicial. Epsilon: `ε`, `eps` o `epsilon`.
