---
source: 35abfb643da144265ccf0bc3a96edbc1_MIT6_005f08_lec13.pdf
topics: [Sudoku, case study, Formula, sample run, modern SAT solvers, summary]
last_processed: 2026-12-10
---

# 07 — Sudoku case study, modern solvers, closing summary

## Bản đồ tiết mục (Section map)

| Trang PDF | Nội dung |
|---|---|
| 32 | "allocating variables": fields `dim`/`size`/`square`/`occupies`; triple loop; `fromFile` |
| 33 | "creating formula": at-most/at-least per row, column, block; "converts to CNF"; `getFormula` |
| 34 | "interpreting the solution": look up each variable in the environment |
| 35–36 | "executing the solver" (`solveStandardPuzzle`, `nanoTime`) and "sample run" (1.000 variables, 24.000 clauses, ≈10 s) |
| 37–38 | "features of modern SAT solvers" (title only), then Sat4J/Chaff/Berkmin/MiniSat and the four techniques |
| 40 | "summary": define by operations; hide the representation; Factory Method |
| 39 | `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]` |

## Tóm tắt

The lecture's end-to-end demonstration: a Sudoku solver built on the abstract types of trang 21–30. It allocates the boolean variables encoding the puzzle (trang 32), generates the constraint formula (trang 33), interprets the environment back into digits (trang 34) and executes the pipeline with timing (trang 35), solving a real puzzle in "about 10 seconds" with 1.000 variables and 24.000 clauses (trang 36). The point is not Sudoku: a problem that looks nothing like propositional logic reduces to `Formula`s over generated variables, is solved by the same `solve` of trang 18, and is read back through `Environment.get`.

## Nội dung chi tiết

### Allocating the variables (trang 32)

```java
public class Sudoku {
  private final int dim;
  private final int size;
  private int [][] square;
  private Formula [][][] occupies;
  public Sudoku (int dim) {
    this.dim = dim;
    size = dim * dim;
    square = new int [size][size];
    occupies = new Formula [size][size][size];
    for (int i = 0; i < size; i++)
      for (int j = 0; j < size; j++)
        for (int k = 0; k < size; k++) {
          Formula l = Formula.makeVariable ("occupies(" + i + ","+ j + ","+ k + ")");
          occupies[i][j][k] = l;
        }
  }
  public static Sudoku fromFile (String filename, int dim) {...}
}
```

The design decision is the **naming scheme**: one propositional variable per (row, column, digit) triple, so with `dim = 3`, `size = 9` and `occupies` holds 9×9×9 = 729 formulas. Both fields are private; the class exposes only `fromFile`, `getFormula`, `interpretSolution`, hiding the representation as trang 9 demands.

### Generating the formula (trang 33)

"create at-most and at-least formulas per row, column, block — my solver converts to CNF" (trang 33). The listing elaborates the row case:

```javapublic Formula getFormula () {
  Formula formula = Formula.TRUE;
  // each symbol appears exactly once in each row
  for (int k = 0; k < size; k++)
    for (int i = 0; i < size; i++) {
      Formula atMost = Formula.TRUE;
      Formula atLeast = Formula.FALSE;
      for (int j = 0; j < size; j++) {
        atLeast = atLeast.or (occupies[i][j][k]);
        for (int j2 = 0; j2 < size; j2++)
          if (j != j2)
            atMost = atMost.and (occupies[i][j][k].implies(
                                 occupies[i][j2][k].not()));
      }
      formula = formula.and (atMost).and (atLeast);
    }
  return formula;
}
```

Three readings:

- **"exactly once" is two constraints**: *at least once* (`or` over 9 candidates) and *at most once* (for every ordered pair `j != j2`).
- **The at-most encoding is quadratic** — 9 positions × 8 implications per group — which is how 729 variables become 24.000 clauses (trang 36) after conversion.
- **Formulas use the lecture's producer vocabulary**: `Formula.TRUE`/`.FALSE` as identities, `and`, `or`, `not`, `implies` returning new `Formula`s.

### Interpreting the solution (trang 34)

```java
public String interpretSolution (Environment e) {
  String result = "";
  for (int i = 0; i < size; i++) {
    String row = "|";
    for (int j = 0; j < size; j++)
      for (int k = 0; k < size; k++) {
        Formula l = occupies[i][j][k];
        if (l.eval(e) == Bool.TRUE)
          row = row + (k+1) + "|";
      }
    result = result + row + "\n";
  }
  return result;
}
```

"just iterate over puzzle, and look up each variable in environment" (trang 34). Two connections: `eval(e)` interprets a variable against the `Environment`, and `== Bool.TRUE` filters — a variable left `UNDEFINED` (trang 22) is simply not printed.

### Executing the solver (trang 35)

```java
public static void solveStandardPuzzle (String filename) throws IOException {
  long started = System.nanoTime();
  System.out.println ("Parsing...");
  Sudoku s = Sudoku.fromFile (filename, 3);
  System.out.println ("Creating SAT formula...");
  Formula f = s.getFormula();
  System.out.println ("Solving...");
  Environment e = f.solve();
  System.out.println ("Interpreting solution...");
  String solution = s.interpretSolution(e);
  System.out.println ("Solution is: \n" + solution);
  long time = System.nanoTime();
  long timeTaken = (time - started);
  System.out.println ("Time:" + timeTaken/1000000 + "ms");
}
```

Four calls — `fromFile`, `getFormula`, `solve`, `interpretSolution` — each preceded by a message, all inside one nanosecond timer. `f.solve()` is called on the `Formula`, so the CNF conversion lives inside `Formula.solve`, whose body is not shown. The run on trang 36 reports 1.000 variables, 24.000 clauses, "about 10 seconds", a 9-row grid and `Time:9211ms` — the deck's only measurement.

### What modern solvers add (trang 37–38)

Four open-source solvers — "Sat4J (all Java) http://www.sat4j.org/", "Chaff http://www.princeton.edu/~chaff", "Berkmin http://eigold.tripod.com/BerkMin.html", "MiniSat http://minisat.se/" — then "what do they do beyond what I've explained?": "learning: if literal choices ABC ended in failure, add {ABC}"; "splitting heuristics: pick the literal to split on carefully"; "randomization: restart with new literal order"; "clever representation invariants (explained later in course)" (trang 38). All four refine the same clause-set search. The slide also cites "'In Classic Math Riddle, DNA Gives a Satisfying Answer', George Johnson, New York Times, March 19, 2002".

### The closing claims (trang 40)

"principles — deﬁne an abstract type by its operations — hide the representation from clients"; "patterns — Factory Method" — the only pattern the lecture named.

## Ví dụ / số liệu

- `dim = 3` → `size = 9` → 729 `occupies` variables (trang 32, 35).
- 1.000 variables, 24.000 clauses, ≈10 s, `Time:9211ms` (trang 36).
- 4 solvers, 4 improvement techniques, 2 principles, 1 pattern (trang 38, 40).

## Ngoại lệ & cảnh báo

- **`Formula` is never defined.** It appears with `TRUE`, `FALSE`, `makeVariable`, `and`, `or`, `not`, `implies`, `eval`, `solve` (trang 32–35), while trang 5 introduced a structural datatype `F = Var + Or + And + Not`. `[KHÔNG RÕ: quan hệ giữa datatype F (trang 5) và lớp Formula (trang 32–34) không được trình bày]`
- **CNF conversion is one sentence**: "my solver converts to CNF" (trang 33); the clause construction and the hand-off to `solve` (trang 18) are not shown.
- **Only one constraint family is shown** — the listing has one loop nest, though the prose promises row, column and block (trang 33).
- **`square` is written but never read** in the excerpts. `[KHÔNG RÕ: cách các giá trị cho trước trong square được đưa vào formula không được hiển thị]`
- **`fromFile` is a stub** (`{...}`), the file format unknown, and its `IOException` is the lecture's only checked exception — a contrast with trang 24's "exceptions are awkward" (trang 32, 35).
- **`Time:9211ms`** has no space after the colon (trang 35, 36).
- **Trang 37 has four words and no footer** (a divider); **trang 39 has no text layer** — `[KHÔNG RÕ: trang slide đồ hoạ, không có lớp văn bản]`.

## Nguồn gốc

[`raw/pdf/mit_6_005_f08_lec13.md`](../raw/pdf/mit_6_005_f08_lec13.md) — trang 32–38, 40, with trang 5, 18, 22, 24 for cross-references. Deck: MIT 6.005, Fall 2008, Lecture 13, Daniel Jackson. Listings reproduced with re-indentation only.

## Chủ đề liên quan

- [`03-dpll-and-the-types-it-needs.md`](03-dpll-and-the-types-it-needs.md) — the `solve` this case study runs.
- [`04-bool-environment-clause-operations.md`](04-bool-environment-clause-operations.md) — `Environment` and `Bool.UNDEFINED`, consumed on trang 34.
- [`06-equality-and-factory-method.md`](06-equality-and-factory-method.md) — the interning that makes 729 generated variables cheap to compare.
- [`01-datatypes-and-data-abstraction.md`](01-datatypes-and-data-abstraction.md) — the principles restated on trang 40.
- Skill: [`../../skill_set/design-immutable-adt/SKILL.md`](../../skill_set/design-immutable-adt/SKILL.md).
