"""
parsing_table.py — Construcción de la Tabla de Análisis Sintáctico Predictivo LL(1)

Reglas de construcción (para cada producción A → α):
  1. Para cada terminal  a  en  FIRST(α):           agregar A→α en M[A, a]
  2. Si  ε ∈ FIRST(α):
       Para cada terminal  b  en  FOLLOW(A):        agregar A→α en M[A, b]

La gramática es LL(1) ↔ ninguna celda contiene más de una producción.
"""

from grammar import Grammar, EPSILON
from first_follow import FirstFollowCalculator


class ParsingTable:

    def __init__(self, grammar: Grammar, calc: FirstFollowCalculator):
        self.g = grammar
        self.calc = calc
        # table: (nt, terminal) → lista de alternativas (cada una es tuple de símbolos)
        self.table: dict[tuple[str, str], list[tuple[str, ...]]] = {}
        self.conflicts: list[tuple[tuple[str, str], list[tuple[str, ...]]]] = []
        self._build()

    # ── Construcción ─────────────────────────────────────────────────────────

    def _add_entry(self, nt: str, terminal: str, rhs: list[str]):
        key = (nt, terminal)
        entry = tuple(rhs)
        if key not in self.table:
            self.table[key] = []
        if entry not in self.table[key]:
            self.table[key].append(entry)

    def _build(self):
        for nt in self.g.non_terminals:
            for rhs in self.g.productions[nt]:
                first_alpha = self.calc.first_of_sequence(rhs)

                # Regla 1
                for t in first_alpha - {EPSILON}:
                    self._add_entry(nt, t, rhs)

                # Regla 2
                if EPSILON in first_alpha:
                    for t in self.calc.follow[nt]:
                        self._add_entry(nt, t, rhs)

        # Detectar conflictos
        self.conflicts = [
            (key, entries)
            for key, entries in self.table.items()
            if len(entries) > 1
        ]

    # ── Propiedades ──────────────────────────────────────────────────────────

    @property
    def is_ll1(self) -> bool:
        return len(self.conflicts) == 0

    # ── Helpers de formato ───────────────────────────────────────────────────

    def _prod_str(self, nt: str, rhs: tuple[str, ...]) -> str:
        return f"{nt}→{' '.join(rhs)}"

    def _cell(self, nt: str, terminal: str) -> str:
        entries = self.table.get((nt, terminal), [])
        if not entries:
            return ''
        return ' / '.join(self._prod_str(nt, r) for r in entries)

    # ── Visualización ─────────────────────────────────────────────────────────

    def display(self) -> str:
        terminals = sorted(self.g.terminals) + ['$']
        nts = self.g.non_terminals

        # Ancho de cada columna (mínimo = ancho del encabezado)
        col_w: dict[str, int] = {}
        for t in terminals:
            max_w = len(t)
            for nt in nts:
                max_w = max(max_w, len(self._cell(nt, t)))
            col_w[t] = max_w + 2   # padding

        nt_w = max(len(nt) for nt in nts)

        # Cabecera
        header = f"  {'NT':>{nt_w}} |"
        for t in terminals:
            header += f" {t:^{col_w[t]}} |"

        sep = "  " + "─" * (len(header) - 2)

        rows: list[str] = [sep, header, sep]
        for nt in nts:
            row = f"  {nt:>{nt_w}} |"
            for t in terminals:
                cell = self._cell(nt, t)
                row += f" {cell:^{col_w[t]}} |"
            rows.append(row)

        rows.append(sep)
        rows.append("")

        if self.is_ll1:
            rows.append("  ✓  La gramática ES LL(1) — no hay conflictos en la tabla.")
        else:
            rows.append("  ✗  La gramática NO es LL(1) — conflictos detectados:")
            for (nt, t), entries in self.conflicts:
                prods = "  |  ".join(self._prod_str(nt, r) for r in entries)
                rows.append(f"       M[{nt}, {t}]  →  {prods}")

        return '\n'.join(rows)
