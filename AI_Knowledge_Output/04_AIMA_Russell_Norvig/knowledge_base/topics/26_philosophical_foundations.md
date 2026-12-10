---
source: AIMA 2nd edition, Chapter 26 "Philosophical Foundations" (book p.947–967; PDF p.976–996)
topics: [weak AI, strong AI, Turing test, argument from disability, mathematical objection, argument from informality, consciousness, mind-body problem, qualia, functionalism, Chinese room, ethics of AI, singularity]
last_processed: 2026-12-09
---

# Chương 26. Philosophical Foundations — Nền tảng triết học (AIMA 2e)

## Bản đồ tiết mục (Section map)

| Mục | Tiêu đề | Tóm tắt 1 dòng | Trang PDF |
|---|---|---|---|
| Mở đầu | Philosophical foundations | Weak vs strong AI | 976 |
| 26.1 | Weak AI: Can Machines Act Intelligently? | Is AI impossible? | 976–977 |
| 26.1 ▸ | Can machines think? The Turing Test | Behavioural test | 977 |
| 26.1 ▸ | The argument from disability | "A machine can never do X" | 977–978 |
| 26.1 ▸ | The mathematical objection | Gödel, Lucas, Penrose | 978–979 |
| 26.1 ▸ | The argument from informality | Rules cannot capture behaviour | 979–981 |
| 26.2 | Strong AI: Can Machines Really Think? | Simulation vs mentality | 981–983 |
| 26.2 ▸ | The argument from consciousness | Jefferson 1949; phenomenology | 981–982 |
| 26.2 ▸ | The mind-body problem | Dualism, materialism, qualia | 983–985 |
| 26.2 ▸ | The "brain in a vat" experiment | Wide vs narrow content | 984–985 |
| 26.2 ▸ | The brain prosthesis experiment | Neuron replacement | 985–987 |
| 26.2 ▸ | The Chinese room | Four axioms; systems reply | 987–989 |
| 26.3 | The Ethics and Risks of Developing AI | Six threats, jobs to survival | 989–993 |
| 26.4 | Summary | Six points | 993 |
| — | Bibliographical and historical notes | Plato to modern debates | 993–995 |
| — | Exercises 26.1–26.8 | Eight problems | 996 |

*▸ = unnumbered subsection.*

## Tóm tắt (Summary)

Philosophers ask how minds work, whether machines could act intelligently and have minds, and what ethics follows. *Weak AI*: machines could act intelligently, or as if intelligent. *Strong AI*: they would actually think, not simulate it. Three objections to weak AI are answered; strong AI is attacked through consciousness, the mind-body problem, two brain experiments and the Chinese room. Six threats close the chapter; the verdict stays inconclusive.

## Nội dung chi tiết (Detailed content)

### Mở đầu: weak AI and strong AI (PDF 976)

Machines acting *as if* intelligent is weak AI; machines *actually thinking* rather than simulating it is strong AI. Most researchers ignore strong AI while the program works, but all should mind ethics — Sayre (1993) urged diverting the field's funding. For any architecture the best program exists: $k$ bits admit $2^k$ programs `[KHÔNG RÕ: lỗi trích xuất]`.

### 26.1 and the Turing Test (PDF 976–977)

"Can machines think?" is ill-defined: airplanes fly, boats do not swim; neither answer guides engineers — only usage differs. Turing (1950) tested behaviour instead: five typed minutes, passed if the interrogator is fooled 30% of the time. His year-2000 forecast failed; ELIZA, MGONZ and ALICE (2001 Loebner Prize) fooled people, none nearing 30% against trained judges.

### The argument from disability (PDF 977–978)

The claim "a machine can never do X", X ranging over kindness, humour, love, strawberries and cream, learning, using words properly. Computers now play chess, steer cars, diagnose disease, make small discoveries. Meehl (1955): statistical learners beat experts in 19 of 20 studies; ETS grades GMAT essays at 97% agreement since 1999. Insight is not thereby shown — only that guesses about underlying processes fail.

### The mathematical objection (PDF 978–979)

$G(F)$ is a sentence of $F$, unprovable in $F$, true if $F$ is consistent. Lucas (1961) and Penrose (1989, 1994) infer machine inferiority. Three replies: finite computers fall under propositional logic, not the theorem; other agents have limits too (Lucas's unassertable sentence; 10 billion sums); humans are inconsistent — Kempe's accepted 1879 four-colour proof fell to Heawood in 1890.

### The argument from informality (PDF 979–981)

Behaviour is too complex for rules; the gap is the qualification problem. Dreyfus (*What Computers Can't Do*, 1972; 1992; *Mind Over Machine*, 1986) attacks GOFAI (Haugeland, 1985), the simplest logical agent. Expertise uses rules as "holistic context"; "the right response just pops into" the grandmaster's head — but how (Dennett, 1984)? His four objections yield to prior knowledge, unsupervised and reinforcement learning, SVMs, active vision.

### 26.2 Strong AI and consciousness (PDF 981–983)

Jefferson (1949) demanded a sonnet written from felt thought. Turing's answer: the argument from consciousness turns on phenomenology and intentionality; other minds are never directly evidenced — hence "the polite convention that everyone thinks". Urea (Wöhler, 1848) is urea; artificial flowers and Chateau Latour are not. Functionalism makes mental states causal intermediates, so isomorphic systems share them; biological naturalism demands neurons' causal powers.

### The mind-body problem and the brain in a vat (PDF 983–985)

Dualism versus materialism ("Brains cause minds"). Obstacles: free will, and why some states feel like something. Atoms are replaced metabolically, so states need coarser types. Intentional states refer outward, brain states inward: wide versus narrow content. A vat brain could desire a hamburger. Qualia: X and Y both say "red" yet feel differently.

### The brain prosthesis experiment (PDF 985–987)

Glymour (mid-1970s), Searle (1980), Moravec (1988): replace each neuron, then reverse. Moravec expects consciousness to survive, Searle (1992) to vanish. Replies: volition cannot vanish instantly without behavioural trace; the subject still says "Ouch", so either the mechanisms persist or consciousness is epiphenomenal; and qualia must be remembered. Churchland (1986): lookup tables would serve.

### The Chinese room (PDF 987–989)

An English speaker follows an English rule book and returns fluent Chinese without understanding it, so the right program is not sufficient for a mind. The systems reply (McCarthy, Wilensky): the system understands, as a CPU does not take cube roots. Four axioms (Searle, 1990), the third merely denying functionalism; the room persuades only the persuaded.

### 26.3 The ethics and risks of developing AI (PDF 989–993)

Six threats. *Jobs*: credit and fraud systems could not exist with human labour, and automation has so far created more, better jobs. *Leisure*: Toffler's halved work week did not arrive; instead longer hours, since 10% more work can bring 100% more income (Frank and Cook, 1996). *Uniqueness*: Weizenbaum (1976); Copernicus and Darwin were survived. *Privacy*: Echelon, McNealy's "zero privacy". *Accountability*: expert systems rank as textbooks; agents can be neither drivers nor asset holders. *Survival*: Good's (1965) explosion, Vinge's singularity, Kurzweil's 2099 merger and transhumanism — though technologies follow S-curves. Machines need not be aggressive unless built so. Robot rights: Asimov (1942) to Spielberg's *A.I.* (2001).

### 26.4 Summary (PDF 993)

Weak versus strong AI; Turing's test and anticipated objections, now ignored; mental states are brain states; strong-AI arguments inconclusive; consciousness a mystery; ultraintelligence the gravest of six threats.

### Bibliographical and historical notes (PDF 993–995)

Plato's *Phaedo* chose dualism over "attunement"; Aristotle was partly functionalist (Nussbaum, 1978); Descartes anticipated the test (1637). Brain-state identity (Place, 1956; Armstrong, 1968), Block (1980), Nagel (1974) on qualia, eliminative materialism (Rorty, 1965), defenders Pylyshyn and Bratman.

### Exercises 26.1–26.8 (PDF 996)

Classify Turing's disabilities; Chinese-room implications; the prosthesis skeptic; a media claim of impossibility; define intelligence, thinking, consciousness; threats and countermeasures; compare with bio-, nano-, nuclear technology; impossible versus too possible.

## Số liệu & dữ kiện

- Turing Test: 5 minutes, 30% threshold; forecast pass by 2000 (977).
- Meehl (1955): learners beat experts in 19 of 20 studies; GMAT essays since 1999, 97% agreement (978).
- Vinge (1993): thirty years; Moravec (2000): 50 years (992).

## Ngoại lệ & cảnh báo

- OCR errors ("A1" for AI, "Godel", "Wohler", "Capek") are normalised; `2^k` and `10'` are glyph reconstructions flagged `[KHÔNG RÕ]`, not exact quotes.
- Running heads put "Section 26.4. Summary" on PDF 994–996 while the bullets sit on 993; book page = PDF page − 29; margin labels (WEAK AI, GOFAI, QUALIA) are glossary terms, not headings.

## Nguồn gốc (Provenance)

Single source: `raw/book/chapters/26_philosophical_foundations.md`, AIMA 2nd edition PDF pages 976–996 (book pages 947–967). Each `###` heading carries its pages; quotations come from the raw text; no external material added.

## Chủ đề liên quan

- [07_logical_agents.md](07_logical_agents.md) — GOFAI as the simplest logical agent, target of the qualification-problem critique.
- [24_perception.md](24_perception.md) — active vision, the sensor-direction objection raised by Dreyfus and Dreyfus.
