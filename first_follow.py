"""
first_follow.py — Cálculo de los conjuntos FIRST y FOLLOW
"""

from grammar import Grammar, EPSILON


class FirstFollowCalculator:
    """
    Calcula los conjuntos FIRST y FOLLOW para cada no-terminal
    de una gramática libre de contexto mediante iteración de punto fijo.

    Algoritmo FIRST
    ───────────────
    Para FIRST(X):
      • Si X es terminal → FIRST(X) = {X}
      • Si X → ε         → ε ∈ FIRST(X)
      • Si X → Y1 Y2...Yk:
          - Agrega FIRST(Yi) − {ε} a FIRST(X)
          - Si ε ∈ FIRST(Yi) para todo i ≤ j, continúa con Yj+1
          - Si ε ∈ FIRST(Yi) ∀i, agrega ε a FIRST(X)

    Algoritmo FOLLOW
    ────────────────
    • $ ∈ FOLLOW(símbolo inicial)
    • Para A → αBβ:
        - FIRST(β) − {ε}  ⊆ FOLLOW(B)
        - Si ε ∈ FIRST(β) → FOLLOW(A) ⊆ FOLLOW(B)
    • Para A → αB (β vacío) → FOLLOW(A) ⊆ FOLLOW(B)
    """

    def __init__(self, grammar: Grammar):
        self.g = grammar
        self.first: dict[str, set[str]] = {nt: set() for nt in grammar.non_terminals}
        self.follow: dict[str, set[str]] = {nt: set() for nt in grammar.non_terminals}
        self._compute_first()
        self._compute_follow()

    # ── FIRST ────────────────────────────────────────────────────────────────

    def first_of_sequence(self, symbols: list[str]) -> set[str]:
        """
        Calcula FIRST de una secuencia de símbolos X1 X2 ... Xk.
        Propaga ε correctamente a través de la cadena.
        """
        result: set[str] = set()
        all_nullable = True

        for sym in symbols:
            sym_first = self._first_sym(sym)
            result |= sym_first - {EPSILON}
            if EPSILON not in sym_first:
                all_nullable = False
                break   # este símbolo no puede ser vacío → detenemos

        if all_nullable:
            result.add(EPSILON)

        return result

    def _first_sym(self, sym: str) -> set[str]:
        """FIRST de un símbolo individual (terminal, no-terminal o ε)."""
        if sym == EPSILON:
            return {EPSILON}
        if sym in self.g.terminals:
            return {sym}
        return self.first.get(sym, set())

    def _compute_first(self):
        """Iteración de punto fijo para todos los no-terminales."""
        changed = True
        while changed:
            changed = False
            for nt in self.g.non_terminals:
                for rhs in self.g.productions[nt]:
                    new_syms = self.first_of_sequence(rhs)
                    prev = len(self.first[nt])
                    self.first[nt] |= new_syms
                    if len(self.first[nt]) > prev:
                        changed = True

    # ── FOLLOW ───────────────────────────────────────────────────────────────

    def _compute_follow(self):
        """Iteración de punto fijo para los conjuntos FOLLOW."""
        # Regla 1: símbolo inicial recibe $
        self.follow[self.g.start_symbol].add('$')

        changed = True
        while changed:
            changed = False
            for nt in self.g.non_terminals:
                for rhs in self.g.productions[nt]:
                    for i, sym in enumerate(rhs):
                        if sym not in self.g.non_terminals:
                            continue  # solo procesamos no-terminales

                        beta = rhs[i + 1:]

                        if beta:
                            first_beta = self.first_of_sequence(beta)
                            to_add = first_beta - {EPSILON}
                            if EPSILON in first_beta:
                                to_add |= self.follow[nt]   # β puede ser ε
                        else:
                            # sym está al final de la producción
                            to_add = self.follow[nt]

                        prev = len(self.follow[sym])
                        self.follow[sym] |= to_add
                        if len(self.follow[sym]) > prev:
                            changed = True

    # ── Visualización ─────────────────────────────────────────────────────────

    def display_first(self) -> str:
        w = max(len(nt) for nt in self.g.non_terminals)
        lines = ["Conjuntos FIRST:"]
        for nt in self.g.non_terminals:
            syms = sorted(self.first[nt], key=lambda x: (x == EPSILON, x))
            lines.append(f"  FIRST({nt:<{w}}) = {{ {', '.join(syms)} }}")
        return '\n'.join(lines)

    def display_follow(self) -> str:
        w = max(len(nt) for nt in self.g.non_terminals)
        lines = ["Conjuntos FOLLOW:"]
        for nt in self.g.non_terminals:
            syms = sorted(self.follow[nt], key=lambda x: (x == '$', x))
            lines.append(f"  FOLLOW({nt:<{w}}) = {{ {', '.join(syms)} }}")
        return '\n'.join(lines)
