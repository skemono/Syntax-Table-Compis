# First, Follow y Tabla LL(1)

Implementación en Python del cálculo de FIRST, FOLLOW y la tabla de análisis sintáctico predictivo LL(1).

## Uso

```bash
python main.py                    # corre las 3 gramáticas + modo interactivo
python main.py --only-predefined  # solo las 3 gramáticas predefinidas
```

### Formato de entrada

```
NT -> sym1 sym2 | sym3 | ε
```

El primer no-terminal declarado es el símbolo inicial. Epsilon: `ε`, `eps` o `epsilon`.

## Gramáticas probadas

| # | Nombre | ¿LL(1)? | Por qué |
|---|--------|---------|---------|
| 1 | Expresiones Aritméticas | ✓ Sí | Gramática de referencia del curso |
| 2 | If-Then-Else (Dangling Else) | ✗ No | Demuestra detección de conflictos: `M[S', e]` recibe dos producciones |
| 3 | Declaraciones de Variables | ✓ Sí | Muestra que ε-producciones no causan conflicto si FIRST ∩ FOLLOW = ∅ |

## Archivos

```
grammar.py       — clase Grammar, parser de texto
first_follow.py  — cálculo de FIRST y FOLLOW (punto fijo)
parsing_table.py — tabla LL(1) y detección de conflictos
main.py          — punto de entrada
```
