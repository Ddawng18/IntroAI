---
source: AIMA 2nd edition, Chapter 27 "AI: Present and Future" (book p.968–976; PDF p.997–1005)
topics: [state of the art, agent components, agent architectures, hybrid architecture, anytime algorithms, metareasoning, bounded rationality, bounded optimality, human-level AI, risks of AI]
last_processed: 2026-12-09
---

# Chương 27. AI: Present and Future — Hiện tại và tương lai của AI (AIMA 2e)

## Bản đồ tiết mục (Section map)

| Mục | Tiêu đề | Tóm tắt 1 dòng | Trang PDF |
|---|---|---|---|
| Mở đầu | AI: Present and Future | Taking stock | 997 |
| 27.1 | Agent Components | Five components audited | 997–999 |
| 27.1 ▸ | Sensors and actuators | Weak point | 997–998 |
| 27.1 ▸ | Keeping track of the world | Filtering | 998 |
| 27.1 ▸ | Projecting and selecting actions | Hierarchy needed | 999 |
| 27.1 ▸ | Utility as preferences | Utilities unbuilt | 999 |
| 27.1 ▸ | Learning | Representations missing | 999 |
| 27.2 | Agent Architectures | Hybrid, reflective | 999–1001 |
| 27.2 ▸ | Hybrid architecture | "All of them"; SOAR | 1000 |
| 27.2 ▸ | Real-time AI | Deliberation controlled | 1000 |
| 27.2 ▸ | Anytime algorithms | Gradual quality | 1000 |
| 27.2 ▸ | Decision-theoretic metareasoning | Value of computation | 1000–1001 |
| 27.2 ▸ | Reflective architecture | World plus computation | 1001 |
| 27.3 | Are We Going in the Right Direction? | Four specifications | 1001–1003 |
| 27.3 ▸ | Perfect and calculative rationality | Infeasible; wrong time | 1001–1002 |
| 27.3 ▸ | Bounded rationality and optimality | Satisficing; best program | 1002 |
| 27.3 ▸ | Asymptotic bounded optimality | $k$-times-faster test | 1002–1003 |
| 27.4 | What if AI Does Succeed? | Three degrees | 1003–1004 |
| 27.4 ▸ | Human-level AI and beyond | Autonomy, survival | 1004 |

*▸ = unnumbered subsection.*

## Tóm tắt (Summary)

The book asks whether progress yields a general-purpose agent. The state of the art is audited component by component: sensors and actuators, world tracking (needs objects and identity), action selection (needs hierarchy), utility (no realistic preference models), learning (no new representations). Architectures must be hybrid, with anytime metalevel reasoning inside a reflective architecture. Perfect and calculative rationality fail, bounded rationality describes, bounded optimality specifies optimal programs.

## Nội dung chi tiết (Detailed content)

### Mở đầu: state of the art (PDF 997)

Part I framed AI as rational agent design, fixed by percepts, actions, goals and environment, with designs from reflex to deliberative and components logical, probabilistic or neural. This chapter asks whether that yields a general agent: §27.1 components, §27.2 architecture, §27.3 whether rational agent design is the right goal ("Not really, but it's OK for now"), §27.4 consequences; Figure 27.1 repeats Figure 2.14.

### 27.1 Sensors and actuators (PDF 997–998)

Interaction was long a glaring weakness: humans supplied inputs and read outputs, robots did low-level tasks without planning. Ready-made programmable robots (Figure 25.4(b)), cheap high-resolution CCD cameras and compact motor drives changed this; MEMS supplies accelerometers, gyroscopes and actuators able to power an artificial flying insect.

### 27.1 Keeping track of the world (PDF 998)

Perception plus internal updating: Chapters 7 and 10 for logical worlds, Chapter 15 for filtering under uncertainty. Systems report "the cup is on the table" but not "Dr. Russell is having a cup of tea with Dr. Norvig"; filters stay propositional-like, without objects and relations, which probability plus first-order logic (Chapter 14) should fix. Identity uncertainty was largely ignored in logic-based AI, which assumed percepts carried object identifiers.

### 27.1 Projecting actions, utility, learning (PDF 999)

Courses of action such as a conversation consist of thousands or millions of primitive steps; only hierarchies make them tractable (Chapter 12).

Expected-utility maximisation is general and avoids conflicting goals and uncertain attainment, but realistic utility functions barely exist, and preferences over states resist decomposition as Bayes nets decompose beliefs. They compile from preferences over state histories, described by reward functions, so a simple reward can yield a very complex utility.

Learning (Chapters 18–20) handles large predictive problems within a given vocabulary; the gap is representations above it — how would a robot invent Office or Cafe, or HavingACupOfTea from RaiseArm and Swallow?

### 27.2 Hybrid architecture (PDF 999–1001)

Which Chapter 2 architecture? "All of them!" Reflexes suit urgency, deliberation allows planning, so a complete agent is hybrid: compilation converts declarative information into efficient reflex representations (Figure 27.2), the purpose of explanation-based learning (Chapter 19). SOAR (Laird et al., 1987) and THEO (Mitchell, 1990) save a generalised solution whenever deliberation solves a problem; the reverse — returning to deliberation when learned reflexes go stale — is less studied.

### 27.2 Real-time control, anytime, metareasoning, reflection (PDF 1000–1001)

Agents must control deliberation: stop when action is demanded and spend the time on the most profitable computations; a taxi seeing an accident must brake or swerve, considering lanes and the truck behind rather than tyre wear. Anytime algorithms (Dean and Boddy, 1988; Horvitz, 1987) improve output gradually so a decision is ready at interruption, under a metalevel test of whether more computation pays (iterative deepening; Zilberstein and Russell, 1996). Decision-theoretic metareasoning (Horvitz, 1989; Russell and Wefald, 1991) applies information value to computations, weighing delay against benefit, and needs compilation to keep overhead small. This is an aspect of a reflective architecture, founded on a joint state space of environment and computation; task-specific algorithms such as alpha-beta search should vanish.

### 27.3 Are we going in the right direction? (PDF 1001–1003)

Dreyfus (1992) likens AI to reaching the moon by climbing a tree: steady progress, wrong direction. Four specifications:

- *Perfect rationality* maximises expected utility at every instant; too expensive.
- *Calculative rationality* returns what was rational at the start of deliberation — the right answer at the wrong time.
- *Bounded rationality* (Simon, 1957) describes satisficing until "good enough"; Nobel-winning (Simon, 1982), though "good enough" is undefined.
- *Bounded optimality* (BO): the program's expected utility is at least that of any other program on the same machine.

BO is achievable (a best program exists), useful, and specifies programs, which designers control. BO programs exist only for simple machines and restricted environments (Etzioni, 1989; Russell et al., 1993); asymptotic bounded optimality (ABO; Russell and Subramanian, 1995) instead accepts a program beaten only on a machine $k$ times faster or larger. BO programs for complex environments will be inelegant: reflex plus deliberation, many knowledge forms, learning, large domain knowledge.

### 27.4 What if AI does succeed? (PDF 1003–1004)

Lodge's *Small World* (1984) asks contradictory theorists "What if you were right?"; AI researchers are rarely asked "What if you succeed?" Modest success changed teaching (Stein, 2002) and software practice, enabling speech recognition, inventory control, surveillance, robots and search engines. Medium success would reach daily life — personal assistants, short-term dislocation, and undesirable autonomous weapons. Large-scale success, human-level intelligence and beyond, would change work, play, and our view of intelligence and consciousness, and could threaten autonomy, freedom and survival, so benefits and risks cannot be separated from ethics. Turing: "We can see only a short distance ahead, but we can see that much remains to be done."

## Số liệu & dữ kiện

- Components audited: five (997–999).
- Rationality specifications: four (1001–1002).
- ABO: beaten only on a machine $k$ times faster or larger (1003).
- Success levels: three (1003–1004).
- Figures cited: 27.1, 27.2, 2.14, 2.15, 25.4(b).

## Ngoại lệ & cảnh báo

- The raw prints no heading for §27.4; it is recovered from the running head `[KHÔNG RÕ: tiêu đề mục không in trong raw]`.
- PDF page 1005 has no text layer `[KHÔNG RÕ: trang scan/ảnh, cần OCR thủ công]` and is not summarised.
- OCR errors ("A1", "pe$orm", "thinlung") are normalised; §27.1–27.3 numbers are confirmed by running heads.
- Figure 27.2's caption is interleaved with diagram text in the raw; book page = PDF page − 29.

## Nguồn gốc (Provenance)

Single source: `raw/book/chapters/27_ai_present_and_future.md`, AIMA 2nd edition PDF pages 997–1005 (book pages 968–976). Each `###` heading carries its pages; quotations come from the raw text; no external material added.

## Chủ đề liên quan

- [01_introduction.md](01_introduction.md) — rational agent design, the framing this chapter re-examines.
- [26_philosophical_foundations.md](26_philosophical_foundations.md) — §26.3's ethical threats, assumed by §27.4.
