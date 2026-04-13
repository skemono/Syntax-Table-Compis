"""
grammar.py — Representación de una Gramática Libre de Contexto (GLC)
"""

EPSILON = 'ε'


class Grammar:
    """
    Almacena una gramática libre de contexto.

    Estructura interna:
        productions: dict  nt -> [ [s1, s2, ...], ... ]
        non_terminals: list  (orden de aparición; el primero es el símbolo inicial)
        terminals: set
        start_symbol: str
    """

    def __init__(self):
        self.productions: dict[str, list[list[str]]] = {}
        self.non_terminals: list[str] = []
        self.terminals: set[str] = set()
        self.start_symbol: str | None = None

    # ── Construcción ─────────────────────────────────────────────────────────

    def add_production(self, lhs: str, rhs_list: list[list[str]]):
        """Agrega las alternativas de una producción para el no-terminal `lhs`."""
        if lhs not in self.productions:
            self.productions[lhs] = []
            self.non_terminals.append(lhs)
            if self.start_symbol is None:
                self.start_symbol = lhs
        self.productions[lhs].extend(rhs_list)

    def finalize(self):
        """Determina los terminales: símbolos que no son no-terminales."""
        self.terminals.clear()
        for nt in self.non_terminals:
            for rhs in self.productions[nt]:
                for sym in rhs:
                    if sym != EPSILON and sym not in self.productions:
                        self.terminals.add(sym)

    # ── Parser de texto ──────────────────────────────────────────────────────

    @classmethod
    def from_text(cls, text: str) -> 'Grammar':
        """
        Parsea una gramática desde texto con el formato:
            NT -> sym1 sym2 | sym3 | ε

        Sinónimos de epsilon aceptados: ε, eps, epsilon
        """
        g = cls()
        for line in text.strip().splitlines():
            line = line.strip()
            if not line or '->' not in line:
                continue

            lhs, rhs_part = line.split('->', 1)
            lhs = lhs.strip()
            if not lhs:
                continue

            rhs_list: list[list[str]] = []
            for alt in rhs_part.split('|'):
                tokens = alt.strip().split()
                if not tokens:
                    rhs_list.append([EPSILON])
                else:
                    normalized = [
                        EPSILON if t in ('ε', 'eps', 'epsilon') else t
                        for t in tokens
                    ]
                    rhs_list.append(normalized)

            if rhs_list:
                g.add_production(lhs, rhs_list)

        g.finalize()
        return g

    # ── Visualización ─────────────────────────────────────────────────────────

    def __str__(self) -> str:
        lines: list[str] = []
        for nt in self.non_terminals:
            alts = [' '.join(rhs) for rhs in self.productions[nt]]
            lines.append(f"  {nt} → {' | '.join(alts)}")
        return '\n'.join(lines)
