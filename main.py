"""
main.py — Punto de entrada
Calculadora de conjuntos FIRST / FOLLOW y Tabla de Análisis Sintáctico LL(1)

Uso:
    python main.py                  # ejecuta las 3 gramáticas predefinidas + modo interactivo
    python main.py --only-predefined  # solo gramáticas predefinidas (sin input)
"""

import sys

# Forzar UTF-8 en Windows para que ε, →, ✓, ✗ se muestren correctamente
if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

from grammar import Grammar
from first_follow import FirstFollowCalculator
from parsing_table import ParsingTable

# ── Gramáticas predefinidas ──────────────────────────────────────────────────

GRAMMARS: dict[str, str] = {

    # ── Gramática 1: Expresiones Aritméticas (vista en clase) ────────────────
    "Gramática 1 — Expresiones Aritméticas": """
E  -> T E'
E' -> + T E' | ε
T  -> F T'
T' -> * F T' | ε
F  -> ( E ) | id
""",

    # ── Gramática 2: If-Then-Else con "Dangling Else" (NO es LL(1)) ──────────
    # Elegida para demostrar la detección de conflictos.
    # Terminales:  i = if   |  t = then  |  e = else  |  a = stmt simple  |  b = bool_expr
    "Gramática 2 — If-Then-Else (Dangling Else)": """
S  -> i E t S S' | a
S' -> e S | ε
E  -> b
""",

    # ── Gramática 3: Declaraciones de Variables (LL(1)) ──────────────────────
    # Elegida para mostrar una gramática LL(1) diferente a la aritmética.
    # Terminales: int, float, bool, id, ,
    "Gramática 3 — Declaraciones de Variables": """
D  -> T id L
L  -> , id L | ε
T  -> int | float | bool
""",
}

# ── Función principal de análisis ────────────────────────────────────────────

def _divider(title: str = ""):
    pad = 56
    if title:
        side = max(2, (pad - len(title) - 2) // 2)
        print(f"\n{'─' * side}  {title}  {'─' * side}")
    else:
        print("\n" + "─" * (pad + 4))


def analyze(name: str, grammar_text: str):
    _divider(name)

    g = Grammar.from_text(grammar_text)
    print("\nGramática ingresada:")
    print(g)

    calc = FirstFollowCalculator(g)
    print(f"\n{calc.display_first()}")
    print(f"\n{calc.display_follow()}")

    table = ParsingTable(g, calc)
    print("\nTabla de Análisis Sintáctico Predictivo:")
    print(table.display())


# ── Modo interactivo ──────────────────────────────────────────────────────────

def interactive_mode():
    _divider("Modo Interactivo")
    print("\nIngrese una gramática (deje una línea vacía para analizar).")
    print("Formato:  NT -> sym1 sym2 | sym3 | ε")
    print("Para salir sin analizar presione Ctrl+C.\n")

    lines: list[str] = []
    try:
        while True:
            line = input("  > ")
            if line.strip() == "" and lines:
                break
            elif line.strip():
                lines.append(line)
    except (EOFError, KeyboardInterrupt):
        print()

    if lines:
        analyze("Gramática Personalizada", '\n'.join(lines))


# ── Entry point ───────────────────────────────────────────────────────────────

def main():
    print("""
╔══════════════════════════════════════════════════════════╗
║     Calculadora  FIRST / FOLLOW / Tabla LL(1)            ║
║     Diseño de Lenguajes de Programación — Abril 2026     ║
╚══════════════════════════════════════════════════════════╝""")

    for name, text in GRAMMARS.items():
        analyze(name, text)

    if "--only-predefined" not in sys.argv:
        _divider()
        interactive_mode()

    print("\n¡Listo!\n")


if __name__ == "__main__":
    main()
