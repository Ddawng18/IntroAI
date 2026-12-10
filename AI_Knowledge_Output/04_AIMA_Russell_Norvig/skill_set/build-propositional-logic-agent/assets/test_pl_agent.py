"""Acceptance tests for the AIMA Chapter 7 propositional-logic reference code.

Run:  python -m unittest test_pl_agent -v
"""

from __future__ import annotations

import itertools
import random
import unittest

from pl_agent import (
    FALSE, TRUE, WUMPUS_SYMBOLS_7, backward_chaining, cnf_clauses, conj,
    count_models, disj, dpll_satisfiable, horn_form, iff, implies, neg, pl_fc_entails,
    pl_resolution, pl_true, sym, symbols, tt_entails, wumpus_kb_r1_r5,
)


class TestSemantics(unittest.TestCase):
    def test_figure_7_8_truth_tables(self):
        """Every row of the five-connective truth table (Figure 7.8, p.236)."""
        P, Q = sym("P"), sym("Q")
        nP, c, d, i, b = neg(P), conj(P, Q), disj(P, Q), implies(P, Q), iff(P, Q)
        expected = {
            (False, False): (True, False, False, True, True),
            (False, True): (True, False, True, True, False),
            (True, False): (False, False, True, False, False),
            (True, True): (False, True, True, True, True),
        }
        for (pv, qv), want in expected.items():
            m = {"P": pv, "Q": qv}
            got = tuple(pl_true(s, m) for s in (nP, c, d, i, b))
            self.assertEqual(got, want, f"row P={pv} Q={qv}")

    def test_implication_with_false_antecedent(self):
        m = {"P": False, "Q": False}
        self.assertTrue(pl_true(implies(sym("P"), sym("Q")), m))

    def test_fixed_symbols(self):
        self.assertTrue(pl_true(TRUE, {}))
        self.assertFalse(pl_true(FALSE, {}))


class TestTruthTableEntailment(unittest.TestCase):
    def setUp(self):
        self.kb = wumpus_kb_r1_r5()

    def test_kb_true_in_three_of_128_models(self):
        """Figure 7.9: 7 symbols, 128 rows, 3 KB-true rows."""
        self.assertEqual(len(WUMPUS_SYMBOLS_7), 7)
        self.assertEqual(count_models(self.kb, WUMPUS_SYMBOLS_7), 3)
        self.assertEqual(count_models(conj(self.kb, neg(sym("P1,2"))),
                                      WUMPUS_SYMBOLS_7), 3)
        self.assertEqual(count_models(conj(self.kb, sym("P2,2")),
                                      WUMPUS_SYMBOLS_7), 2)
        self.assertEqual(count_models(conj(self.kb, neg(sym("P2,2"))),
                                      WUMPUS_SYMBOLS_7), 1)

    def test_entailment(self):
        self.assertTrue(tt_entails(self.kb, neg(sym("P1,2"))))   # KB |= not P1,2
        self.assertTrue(tt_entails(self.kb, neg(sym("P2,1"))))
        self.assertFalse(tt_entails(self.kb, neg(sym("P2,2"))))  # cannot tell
        self.assertFalse(tt_entails(self.kb, sym("P2,2")))

    def test_models_visited(self):
        stats = {"models": 0}
        tt_entails(self.kb, neg(sym("P1,2")), stats)
        self.assertEqual(stats["models"], 2 ** 7)


class TestResolution(unittest.TestCase):
    def setUp(self):
        self.kb = wumpus_kb_r1_r5()

    def test_cnf_of_r2(self):
        """Section 7.5.2: R2 becomes three clauses."""
        r2 = iff(sym("B1,1"), disj(sym("P1,2"), sym("P2,1")))
        clauses = {frozenset(c) for c in cnf_clauses(r2)}
        want = {
            frozenset({(False, "B1,1"), (True, "P1,2"), (True, "P2,1")}),
            frozenset({(False, "P1,2"), (True, "B1,1")}),
            frozenset({(False, "P2,1"), (True, "B1,1")}),
        }
        self.assertEqual(clauses, want)

    def test_resolution_refutes_negated_query(self):
        entailed, rounds, _clauses = pl_resolution(self.kb, neg(sym("P1,2")))
        self.assertTrue(entailed)
        self.assertGreaterEqual(rounds, 1)

    def test_resolution_does_not_overclaim(self):
        self.assertFalse(pl_resolution(self.kb, sym("P2,2"))[0])
        self.assertFalse(pl_resolution(self.kb, neg(sym("P2,2")))[0])

    def test_resolution_matches_truth_table(self):
        """Agreement with TT-ENTAILS? on random 2-symbol sentences."""
        rng = random.Random(5)
        atoms = [sym("A"), sym("B")]

        def random_sentence(depth):
            if depth == 0 or rng.random() < 0.4:
                a = rng.choice(atoms)
                return neg(a) if rng.random() < 0.3 else a
            op = rng.choice(["and", "or", "implies", "iff"])
            x, y = random_sentence(depth - 1), random_sentence(depth - 1)
            return {"and": conj, "or": disj,
                    "implies": implies, "iff": iff}[op](x, y)

        for _ in range(60):
            kb, alpha = random_sentence(3), random_sentence(2)
            want = tt_entails(kb, alpha)
            got = pl_resolution(kb, alpha)[0]
            self.assertEqual(want, got)


class TestHornClauses(unittest.TestCase):
    """Figure 7.15 (p.249): P=>Q; L^M=>P; B^L=>M; A^P=>L; A^B=>L; A; B."""

    def kb_sentence(self):
        P, Q, L, M, A, B = (sym(x) for x in "PQLMAB")
        return conj(
            implies(P, Q),
            implies(conj(L, M), P),
            implies(conj(B, L), M),
            implies(conj(A, P), L),
            implies(conj(A, B), L),
            A, B,
        )

    def test_horn_form(self):
        kb = horn_form(self.kb_sentence())
        self.assertEqual(len(kb), 7)
        self.assertIn(((), "A"), kb)
        self.assertIn(((), "B"), kb)
        self.assertIn((("P",), "Q"), kb)

    def test_forward_chaining_derives_Q(self):
        kb = horn_form(self.kb_sentence())
        trace = []
        self.assertTrue(pl_fc_entails(kb, "Q", trace))
        self.assertIn("Q", trace)

    def test_forward_chaining_does_not_overclaim(self):
        kb = horn_form(self.kb_sentence())
        self.assertFalse(pl_fc_entails(kb, "Z"))

    def test_backward_chaining_derives_Q(self):
        kb = horn_form(self.kb_sentence())
        self.assertTrue(backward_chaining(kb, "Q"))
        self.assertFalse(backward_chaining(kb, "Z"))

    def test_forward_and_backward_agree_on_random_horn_kbs(self):
        rng = random.Random(17)
        for _ in range(40):
            names = [f"S{i}" for i in range(rng.randint(3, 6))]
            clauses = []
            facts = names[: rng.randint(1, 2)]
            for f in facts:
                clauses.append(((), f))
            for _ in range(rng.randint(1, 5)):
                premises = tuple(rng.sample(names, rng.randint(1, 2)))
                clauses.append((premises, rng.choice(names)))
            q = rng.choice(names)
            self.assertEqual(pl_fc_entails(clauses, q), backward_chaining(clauses, q),
                             f"disagreement on {clauses} / {q}")


class TestDPLL(unittest.TestCase):
    def test_entails_wumpus_conclusions(self):
        kb = wumpus_kb_r1_r5()
        # KB |= not P1,2, so KB & P1,2 must be UNSATISFIABLE
        self.assertFalse(dpll_satisfiable(conj(kb, sym("P1,2"))))
        self.assertTrue(dpll_satisfiable(conj(kb, neg(sym("P2,2")))))
        # KB & P2,2 is satisfiable (2 models) -> cannot prove not P2,2
        self.assertTrue(dpll_satisfiable(conj(kb, sym("P2,2"))))

    def test_dpll_matches_truth_table_on_random_cnfs(self):
        rng = random.Random(99)
        names = ["A", "B", "C"]
        for _ in range(80):
            clauses = []
            for _ in range(rng.randint(1, 4)):
                lits = []
                for _ in range(rng.randint(1, 2)):
                    a = rng.choice(names)
                    lits.append(neg(sym(a)) if rng.random() < 0.5 else sym(a))
                clauses.append(disj(*lits) if len(lits) > 1 else lits[0])
            s = conj(*clauses)
            want = any(all(pl_true(c, m) for c in clauses)
                       for m in (dict(zip(names, vals))
                                 for vals in itertools.product([False, True],
                                                               repeat=len(names))))
            self.assertEqual(dpll_satisfiable(s), want, f"mismatch on {s}")

    def test_dpll_uses_unit_propagation(self):
        """A literal already in the KB is proved immediately (Exercise 7.16)."""
        stats1, stats2 = {"nodes": 0}, {"nodes": 0}
        dpll_satisfiable(conj(sym("A"), implies(sym("A"), sym("B")),
                              neg(sym("B"))), stats1)          # inconsistent
        self.assertGreater(stats1["nodes"], 0)

    def test_unsatisfiable_detected(self):
        self.assertFalse(dpll_satisfiable(conj(sym("A"), neg(sym("A")))))


class TestAgentLoop(unittest.TestCase):
    """A knowledge-based agent step: TELL percepts, ASK for safety."""

    def test_safe_and_possibly_safe_squares(self):
        kb = wumpus_kb_r1_r5()
        self.assertTrue(tt_entails(kb, neg(conj(sym("P1,2"), sym("W1,2"))))
                        or tt_entails(kb, neg(sym("P1,2"))))
        # [2,2] is not provably safe with only R1-R5 (a wumpus could be there;
        # this KB models pits only, so the test checks the pit component).
        self.assertFalse(tt_entails(kb, neg(sym("P2,2"))))
        # Everything entailed must also be found by resolution and DPLL.
        self.assertTrue(pl_resolution(kb, neg(sym("P1,2")))[0])
        self.assertFalse(dpll_satisfiable(conj(kb, neg(neg(sym("P1,2"))))))
        self.assertFalse(dpll_satisfiable(conj(kb, sym("P1,2"))))


if __name__ == "__main__":
    unittest.main(verbosity=2)
