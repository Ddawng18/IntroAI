"""Reference implementation of the propositional-logic agent of AIMA 2e, Chapter 7.

Algorithms reproduced (book names and semantics):
  PL-TRUE?(s, m)                 (Exercise 7.3; semantics of Figure 7.8)
  TT-ENTAILS? / TT-CHECK-ALL     (Figure 7.10, PDF p.238)
  PL-RESOLUTION / PL-RESOLVE     (Figure 7.12, PDF p.245) with CNF conversion
  PL-FC-ENTAILS?                 (Figure 7.14, PDF p.248) for Horn clauses
  DPLL-SATISFIABLE? / DPLL       (Figure 7.16, PDF p.251)
  backward chaining              (described in Section 7.5.7; the book leaves the
                                 detailed algorithm as an exercise)

Sentence representation (immutable tuples):
  ('sym', 'P1,2')            proposition symbol
  ('true',) ('false',)       the two fixed symbols
  ('not', s)                 negation
  ('and', (s1, s2, ...))     conjunction
  ('or',  (s1, s2, ...))     disjunction
  ('implies', a, b)          implication
  ('iff', a, b)              biconditional
"""

from __future__ import annotations

import itertools
from typing import Dict, FrozenSet, Iterable, List, Sequence, Set, Tuple

Symbol = str
Model = Dict[Symbol, bool]
Clause = FrozenSet[Tuple[bool, Symbol]]     # (True, 'P') is the literal P


# --------------------------------------------------------------------------- #
# 1. PL-TRUE?  (semantics; Figure 7.8 truth tables)
# --------------------------------------------------------------------------- #
def pl_true(s, model: Model) -> bool:
    """Truth of sentence s in a *complete* model (total assignment)."""
    op = s[0]
    if op == "sym":
        return model[s[1]]
    if op == "true":
        return True
    if op == "false":
        return False
    if op == "not":
        return not pl_true(s[1], model)
    if op == "and":
        return all(pl_true(x, model) for x in s[1])
    if op == "or":
        return any(pl_true(x, model) for x in s[1])
    if op == "implies":
        return (not pl_true(s[1], model)) or pl_true(s[2], model)
    if op == "iff":
        return pl_true(s[1], model) == pl_true(s[2], model)
    raise ValueError(f"bad sentence {s!r}")


def symbols(s, acc: Set[Symbol] | None = None) -> Set[Symbol]:
    acc = set() if acc is None else acc
    op = s[0]
    if op == "sym":
        acc.add(s[1])
    elif op in ("not",):
        symbols(s[1], acc)
    elif op in ("and", "or"):
        for x in s[1]:
            symbols(x, acc)
    elif op in ("implies", "iff"):
        symbols(s[1], acc)
        symbols(s[2], acc)
    return acc


# convenience constructors
def sym(name): return ("sym", name)
def neg(s): return ("not", s)
def conj(*xs): return ("and", tuple(xs))
def disj(*xs): return ("or", tuple(xs))
def implies(a, b): return ("implies", a, b)
def iff(a, b): return ("iff", a, b)
TRUE = ("true",)
FALSE = ("false",)


# --------------------------------------------------------------------------- #
# 2. TT-ENTAILS?  (Figure 7.10)  -- sound, complete, O(2^n) time, O(n) space
# --------------------------------------------------------------------------- #
def tt_entails(kb, alpha, stats: dict | None = None) -> bool:
    stats = stats if stats is not None else {"models": 0}
    syms = sorted(symbols(conj(kb, alpha)))
    return tt_check_all(kb, alpha, syms, {}, stats)


def tt_check_all(kb, alpha, syms: List[Symbol], model: Model,
                 stats: dict) -> bool:
    if not syms:
        stats["models"] += 1
        if pl_true(kb, model):
            return pl_true(alpha, model)
        return True
    first, rest = syms[0], syms[1:]
    return (tt_check_all(kb, alpha, rest, {**model, first: True}, stats)
            and tt_check_all(kb, alpha, rest, {**model, first: False}, stats))


def count_models(kb, over: Iterable[Symbol]) -> int:
    """Number of total assignments to `over` that satisfy kb (Figure 7.9)."""
    syms = sorted(set(over))
    total = 0
    for values in itertools.product([False, True], repeat=len(syms)):
        model = dict(zip(syms, values))
        if pl_true(kb, model):
            total += 1
    return total


# --------------------------------------------------------------------------- #
# 3. CNF conversion + PL-RESOLUTION  (Figures 7.11, 7.12)
# --------------------------------------------------------------------------- #
def eliminate_iff(s):
    op = s[0]
    if op == "iff":
        a, b = s[1], s[2]
        return conj(implies(eliminate_iff(a), eliminate_iff(b)),
                    implies(eliminate_iff(b), eliminate_iff(a)))
    if op == "not":
        return ("not", eliminate_iff(s[1]))
    if op in ("and", "or"):
        return (op, tuple(eliminate_iff(x) for x in s[1]))
    if op == "implies":
        return ("implies", eliminate_iff(s[1]), eliminate_iff(s[2]))
    return s


def eliminate_implies(s):
    op = s[0]
    if op == "implies":
        return disj(neg(eliminate_implies(s[1])), eliminate_implies(s[2]))
    if op == "not":
        return ("not", eliminate_implies(s[1]))
    if op in ("and", "or"):
        return (op, tuple(eliminate_implies(x) for x in s[1]))
    return s


def push_negation(s):
    """NNF: negations only in front of symbols (double negation + De Morgan)."""
    op = s[0]
    if op == "not":
        inner = s[1]
        iop = inner[0]
        if iop == "not":
            return push_negation(inner[1])
        if iop == "and":
            return disj(*[push_negation(neg(x)) for x in inner[1]])
        if iop == "or":
            return conj(*[push_negation(neg(x)) for x in inner[1]])
        if iop == "true":
            return FALSE
        if iop == "false":
            return TRUE
        return neg(push_negation(inner))          # literal
    return _map_children(s, push_negation)


def distribute(s):
    """Return a conjunction of clauses: ('and', (('or', lits), ...))."""
    op = s[0]
    if op == "and":
        parts = [distribute(x) for x in s[1]]
        clauses = []
        for p in parts:
            clauses.extend(p[1] if p[0] == "and" else (p,))
        return ("and", tuple(clauses))
    if op == "or":
        parts = [distribute(x) for x in s[1]]
        # cross product (distribution of V over A)
        clause_sets = []
        for p in parts:
            clause_sets.append(list(p[1]) if p[0] == "and" else [p])
        result = []
        for combo in itertools.product(*clause_sets):
            lits = []
            for c in combo:
                lits.extend(c[1] if c[0] == "or" else (c,))
            result.append(("or", tuple(_dedupe(lits))))
        return ("and", tuple(result))
    return s


def _dedupe(items):
    seen, out = set(), []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def _map_children(s, fn):
    op = s[0]
    if op == "not":
        return ("not", fn(s[1]))
    if op in ("and", "or"):
        return (op, tuple(fn(x) for x in s[1]))
    return s


def to_cnf(s):
    """Four-step conversion: iff, implies, move negations in, distribute."""
    return distribute(push_negation(eliminate_implies(eliminate_iff(s))))


def cnf_clauses(s) -> List[Clause]:
    """Clauses of a sentence as frozensets of (polarity, symbol) literals."""
    cnf = to_cnf(s)
    clause_sentences = cnf[1] if cnf[0] == "and" else (cnf,)
    out = []
    for c in clause_sentences:
        lits = []
        for lit in (c[1] if c[0] == "or" else (c,)):
            if lit[0] == "sym":
                lits.append((True, lit[1]))
            elif lit[0] == "not" and lit[1][0] == "sym":
                lits.append((False, lit[1][1]))
            elif lit[0] == "true":
                lits.append((True, "$TRUE"))
            elif lit[0] == "false":
                lits.append((False, "$TRUE"))
            else:
                raise ValueError(f"not CNF: {lit!r}")
        out.append(frozenset(lits))
    return out


EMPTY_CLAUSE: Clause = frozenset()


def pl_resolve(ci: Clause, cj: Clause) -> Set[Clause]:
    """All resolvents of two clauses (factoring is implicit: clauses are sets)."""
    resolvents = set()
    for sign, name in ci:
        if (not sign, name) in cj:
            new = (ci - {(sign, name)}) | (cj - {(not sign, name)})
            resolvents.add(frozenset(new))
    return resolvents


def pl_resolution(kb_sentence, alpha, max_rounds: int = 1000):
    """Return (entailed?, rounds, clauses) for KB |= alpha by refutation."""
    clauses = set(cnf_clauses(conj(kb_sentence, neg(alpha))))
    for rnd in range(1, max_rounds + 1):
        new = set()
        clist = list(clauses)
        for i in range(len(clist)):
            for j in range(i + 1, len(clist)):
                for resolvent in pl_resolve(clist[i], clist[j]):
                    if resolvent == EMPTY_CLAUSE:
                        return True, rnd, clauses
                    new.add(resolvent)
        if new <= clauses:
            return False, rnd, clauses
        clauses |= new
    raise RuntimeError("resolution did not terminate within max_rounds")


# --------------------------------------------------------------------------- #
# 4. Horn clauses: forward and backward chaining  (Figures 7.14, 7.15)
# --------------------------------------------------------------------------- #
def horn_form(s) -> List[Tuple[Tuple[Symbol, ...], Symbol]]:
    """Convert a KB of definite clauses into [(premises, head), ...].

    A fact becomes ((), head); an integrity constraint is rejected.
    """
    out = []
    for clause in cnf_clauses(s):
        positives = [name for sign, name in clause if sign]
        negatives = tuple(name for sign, name in clause if not sign)
        if len(positives) > 1:
            raise ValueError(f"not a Horn clause (two positive literals): {clause}")
        if not positives:
            raise ValueError(f"integrity constraint not supported: {clause}")
        out.append((negatives, positives[0]))
    return out


def pl_fc_entails(kb: Sequence[Tuple[Tuple[Symbol, ...], Symbol]],
                  q: Symbol, trace: List[Symbol] | None = None) -> bool:
    """Figure 7.14: agenda + count table; runs in linear time."""
    count = [len(premises) for premises, _head in kb]
    inferred: Dict[Symbol, bool] = {}
    agenda: List[Symbol] = [head for premises, head in kb if not premises]
    index: Dict[Symbol, List[int]] = {}
    for i, (premises, _head) in enumerate(kb):
        for p in premises:
            index.setdefault(p, []).append(i)
    while agenda:
        p = agenda.pop()
        if trace is not None:
            trace.append(p)
        if p == q:
            return True
        if not inferred.get(p, False):
            inferred[p] = True
            for i in index.get(p, []):
                count[i] -= 1
                if count[i] == 0:
                    agenda.append(kb[i][1])
    return False


def backward_chaining(kb: Sequence[Tuple[Tuple[Symbol, ...], Symbol]],
                      q: Symbol, assumed: Set[Symbol] | None = None,
                      depth: int = 0) -> bool:
    """Goal-directed reasoning: prove q from implications that conclude q.

    Section 7.5.7 describes this algorithm but leaves the code as an exercise,
    so this is the direct transcription of that description (no memoisation, to
    keep the proof tree visible).
    """
    assumed = set() if assumed is None else assumed
    if q in assumed:                      # cycle guard: do not prove q from q
        return False
    if depth > 200:
        raise RecursionError("proof too deep; likely a cyclic KB")
    for premises, head in kb:
        if head != q:
            continue
        if all(backward_chaining(kb, p, assumed | {q}, depth + 1)
               for p in premises):
            return True
    return False


# --------------------------------------------------------------------------- #
# 5. DPLL  (Figure 7.16)
# --------------------------------------------------------------------------- #
def dpll_satisfiable(s, stats: dict | None = None) -> bool:
    stats = stats if stats is not None else {"nodes": 0}
    clauses = cnf_clauses(s)
    return dpll(clauses, sorted(symbols(s)), {}, stats)


def dpll(clauses: List[Clause], syms: List[Symbol], model: Model,
         stats: dict) -> bool:
    stats["nodes"] += 1
    if all(_clause_true(c, model) for c in clauses):
        return True
    if any(_clause_false(c, model) for c in clauses):
        return False

    pure = find_pure_symbol(syms, clauses, model)
    if pure is not None:
        p, value = pure
        return dpll(clauses, [x for x in syms if x != p], {**model, p: value}, stats)

    unit = find_unit_clause(clauses, model)
    if unit is not None:
        p, value = unit
        return dpll(clauses, [x for x in syms if x != p], {**model, p: value}, stats)

    p, rest = syms[0], syms[1:]
    return (dpll(clauses, rest, {**model, p: True}, stats)
            or dpll(clauses, rest, {**model, p: False}, stats))


def _literal_value(lit: Tuple[bool, Symbol], model: Model):
    sign, name = lit
    if name not in model:
        return None
    return model[name] == sign


def _clause_true(clause: Clause, model: Model) -> bool:
    return any(_literal_value(l, model) is True for l in clause)


def _clause_false(clause: Clause, model: Model) -> bool:
    return all(_literal_value(l, model) is False for l in clause)


def find_pure_symbol(syms: List[Symbol], clauses: List[Clause], model: Model):
    """A symbol appearing with only one sign (ignoring already-true clauses)."""
    for p in syms:
        if p in model:
            continue
        pos = neg_ = False
        for clause in clauses:
            if _clause_true(clause, model):
                continue
            for sign, name in clause:
                if name == p:
                    if sign:
                        pos = True
                    else:
                        neg_ = True
        if pos and not neg_:
            return p, True
        if neg_ and not pos:
            return p, False
    return None


def find_unit_clause(clauses: List[Clause], model: Model):
    """A clause with all literals but one already false in the model."""
    for clause in clauses:
        if _clause_true(clause, model):
            continue
        unknown = [l for l in clause if _literal_value(l, model) is None]
        if len(unknown) == 1:
            sign, name = unknown[0]
            return name, sign
    return None


# --------------------------------------------------------------------------- #
# 6. The wumpus-world KB used throughout Chapter 7
# --------------------------------------------------------------------------- #
def wumpus_kb_r1_r5():
    """R1..R5 of Section 7.4 (p.208): pits only, no wumpus."""
    return conj(
        neg(sym("P1,1")),                                             # R1
        iff(sym("B1,1"), disj(sym("P1,2"), sym("P2,1"))),              # R2
        iff(sym("B2,1"), disj(sym("P1,1"), sym("P2,2"), sym("P3,1"))), # R3
        neg(sym("B1,1")),                                             # R4
        sym("B2,1"),                                                  # R5
    )


WUMPUS_SYMBOLS_7 = ["B1,1", "B2,1", "P1,1", "P1,2", "P2,1", "P2,2", "P3,1"]
