---
source: AIMA 2nd edition, Chapter 22 "Communication" (PDF 819–862 = book 790–833)
topics: [communication, speech acts, formal grammar, BNF, lexicon, parsing, chart parsing, DCG, augmented grammars, semantics, quasi-logical form, ambiguity, discourse, grammar induction]
last_processed: 2026-12-09
---

# 22 — Communication (Giao tiếp)

Source: `raw/book/chapters/22_communication.md`; **PDF page N = book page N − 29** (PDF 819 / book 790 → PDF 862 / book 833).

## Bản đồ tiết mục (Section map)

| Mục | Tiêu đề | Tóm tắt 1 dòng | Trang PDF |
|---|---|---|---|
| **22.1** | Communication as Action | Speech acts are actions | 819 |
| 22.1.1 | Fundamentals of language | Formal language, grammar, BNF | 820 |
| 22.1.2 | The component steps of communication | Seven processes | 821 |
| **22.2** | A Formal Grammar for a Fragment of English | $\mathcal{E}_0$ defined | 824 |
| 22.2.1 | The Lexicon of $\mathcal{E}_0$ | Open vs closed classes | 824 |
| 22.2.2 | The Grammar of $\mathcal{E}_0$ | Five nonterminals | 825 |
| **22.3** | Syntactic Analysis (Parsing) | Search formulations | 827 |
| 22.3.1 | Efficient parsing | Chart parsing | 829 |
| **22.4** | Augmented Grammars | Case, agreement, DCG | 835 |
| 22.4.1 | Verb subcategorization | Complements vs adjuncts | 837 |
| 22.4.2 | Generative capacity of augmented grammars | Rule schemata | 838 |
| **22.5** | Semantic Interpretation | Compositional FOL | 839 |
| 22.5.1 | The semantics of an English fragment | "John loves Mary" | 840 |
| 22.5.2 | Time and tense | Event calculus | 841 |
| 22.5.3 | Quantification | Scope via QLF | 842 |
| 22.5.4 | Pragmatic Interpretation | Indexicals; commands | 844 |
| 22.5.5 | Language generation with DCGs | DCGs reversed | 846 |
| **22.6** | Ambiguity and Disambiguation | Lexical to metaphorical | 847 |
| 22.6.1 | Disambiguation | Argmax likelihood | 849 |
| **22.7** | Discourse Understanding | Reference; coherence | 850 |
| 22.7.1 | Reference resolution | Constraints; Hobbs | 850 |
| 22.7.2 | The structure of coherent discourse | Coherence relations | 851 |
| **22.8** | Grammar Induction | SEQUITUR; CHILL | 853 |
| **22.9** | Summary | Nine themes | 855 |
| — | Bibliographical and historical notes | Speech acts to NLP | 856 |
| — | Exercises | 22.1–22.14 | 860 |

## Tóm tắt (Summary)

Communication "is the intentional exchange of information brought about by the production and perception of signs drawn from a shared system of conventional signs." Producing language is a **speech act**; understanding one is **plan recognition** over ambiguous input. §22.1 gives the seven-process episode; §22.2–22.3 define the BNF grammar $\mathcal{E}_0$ and parse it with the $O(n^3)$ **chart parser**; §22.4–22.5 add augmentations, DCGs and quasi-logical form; §22.6–22.8 cover ambiguity, discourse and induction.

## Nội dung chi tiết (Detailed content)

### 22.1 Communication as Action (PDF 819–820)

Behavioural backdrop: vervet monkeys warn of leopards and eagles with different calls; only humans "can reliably communicate an unbounded number of qualitatively different messages." "One of the actions available to an agent is to produce language. This is called a **speech act**" — "speech" as in free speech, so e-mail counts. Acts query, inform, request, **direct**, acknowledge, promise, or **declare** (*I now pronounce you man and wife*).

### 22.1.1 Fundamentals of language (PDF 820–822)

"A **formal language** is defined as a (possibly infinite) set of **strings**"; "a **grammar** is a finite set of rules that specifies a language"; **pragmatics** is "the actual meaning of the string as it is spoken in a given situation". **Phrase structure** makes $NP$, $VP$, $S$ nonterminals rewritten in Backus-Naur form:

$$S \to NP\ VP$$

Chomsky's four classes descend in power: **recursively enumerable** ($AB \to C$), **context-sensitive** ($a^nb^nc^n$), **context-free** ($a^nb^n$), **regular** ($a^*b^*$).

### 22.1.2 The component steps of communication (PDF 821–824)

Seven processes: **intention**, **generation**, **synthesis**, **perception**, **analysis** (syntactic, semantic, pragmatic), **disambiguation**, **incorporation** — the act is *evidence*, not confirmation. Pragmatics also fixes the situation ($Now \to S_9$); sample **dialogue**: "I feel a breeze." / "Go to 1 2." / "Go north."

### 22.2 A Formal Grammar for a Fragment of English (PDF 824)

$\mathcal{E}_0$ covers wumpus statements; a complete grammar of English is unlikely ever to be devised, "if only because no two persons would agree entirely on what constitutes valid English."

### 22.2.1 The Lexicon of $\mathcal{E}_0$ (PDF 824–825)

Fig. 22.3: Noun $\to$ stench | breeze | … | gold; Verb $\to$ is | see | … | turn; Name, Article, Preposition, Conjunction, Digit $\to$ 0…9. Nouns, verbs, adjectives, adverbs are **open classes** ("tens of thousands", plus *MP3*); the rest are **closed classes**, "a few to a few dozen".

### 22.2.2 The Grammar of $\mathcal{E}_0$ (PDF 825–826)

Five nonterminals; Fig. 22.4 pairs each rule with an example:

$$S \to NP\ VP \mid S\ Conj\ S \qquad NP \to Pron \mid Name \mid Noun \mid Art\ Noun \mid Digit\ Digit \mid NP\ PP \mid NP\ RelCl$$
$$VP \to Verb \mid VP\ NP \mid VP\ Adj \mid VP\ PP \mid VP\ Adv \quad PP \to Prep\ NP \quad RelCl \to that\ VP$$

It **overgenerates** (*Me go Boston*) and **undergenerates** (*I think the wumpus is smelly*).

### 22.3 Syntactic Analysis (Parsing) (PDF 827–829)

**Top-down**: start at $[S:?]$, expand the leftmost unknown node, goal = leaves match the input. **Bottom-up**: start from the word list, replace a subsequence matching a rule's RHS by its LHS, goal = one tree rooted at $S$. Top-down loops on **left-recursive** rules $X \to X\dots$.

### 22.3.1 Efficient parsing (PDF 829–834)

*Have the students in section 2 … take/taken the exam?* diverge only at word eleven, so the long $NP$ must be cached in a **chart**. Edges are **dotted rules**: $[0,2,S \to NP \bullet VP]$ means an $NP$ spans 0–2 and "if we could find a $VP$ to follow it, then we would have an $S$"; a final dot makes a **complete** edge. **PREDICTOR** predicts, **SCANNER** consumes words, **EXTENDER** joins edges. Space $O(kn^2)$, time $O(n^3)$; a **packed forest** packs $2^n$ parses polynomially.

### 22.4 Augmented Grammars (PDF 835–838)

$\mathcal{E}_0$ yields *Me smell a stench* because it ignores **case**; splitting $NP_S/NP_O$ gives $\mathcal{E}_1$ but duplicates every rule. So **augment** — $NP(case)$, $Pronoun(case)$. This is **definite clause grammar**: $S \to NP\ VP$ abbreviates $NP(s_1) \wedge VP(s_2) \Rightarrow S(s_1+s_2)$, so parsing is logical inference and the same grammar parses and generates. The price: "we give up the guarantees of $O(n^3)$".

### 22.4.1 Verb subcategorization (PDF 837–838)

$\mathcal{E}_2$ gives each verb a **subcategorization list** of **complements**: $Verb([NP,PP]) \to give \mid hand$, and *give* also takes $[NP,NP]$. With $S \to NP(Subjective)\ VP([])$, *I grab the gold* parses but *You give* does not; **adjuncts** (*now*, *on Tuesday*) attach to any $VP$.

### 22.4.2 Generative capacity of augmented grammars (PDF 838)

A rule schema's power depends on its value combinations: finitely many keeps CFG power, infinitely many exceeds it — $a^nb^nc^n$ via $S(n) \to A(n)\,B(n)\,C(n)$, $A(1) \to a$, $A(n{+}1) \to a\,A(n)$.

### 22.5 Semantic Interpretation (PDF 839–840)

Meaning is extracted compositionally into FOL: $NP([x,y]) \to Digit(x)\ Digit(y)$ and $Number(x) \to Number(x_1)\ Digit(x_2)\ \{x = 10x_1+x_2\}$, so $3+(4\div2)$ has root $Exp(5)$.

### 22.5.1 The semantics of an English fragment (PDF 840–841)

*loves Mary* is the predicate $\lambda x\,Loves(x,Mary)$ and *loves* is $\lambda y\lambda x\,Loves(x,y)$:

$$S(rel(obj)) \to NP(obj)\ VP(rel) \qquad VP(rel(obj)) \to Verb(rel)\ NP(obj)$$

giving $(\lambda x\,Loves(x,Mary))(John) \equiv Loves(John,Mary)$.

### 22.5.2 Time and tense (PDF 841)

Event calculus: present $\exists e\,Loves(John,Mary) \wedge During(Now,e)$; past the same with $After(Now,e)$. Only lexical rules change.

### 22.5.3 Quantification (PDF 842–844)

*Every agent smells a wumpus* has two readings:

$$\forall a\, a\in Agents \Rightarrow \exists w\, w\in Wumpuses \wedge \exists e\, e\in Smell(a,w) \wedge During(Now,e)$$
$$\exists w\, w\in Wumpuses \wedge \forall a\, a\in Agents \Rightarrow \exists e\, e\in Smell(a,w) \wedge During(Now,e)$$

Because meaning lives in the $NP$, grammars interpose **quasi-logical form**: FOL plus $\lambda$-expressions and **quantified terms** $[\forall a\,a\in Agents]$. Each $[q\,x\,P(x)]$ in $Q$ becomes $x$, with $Q$ wrapped as $q\,x\,P(x)\ op\ Q$. QLF keeps both scope orders but cannot choose.

### 22.5.4 Pragmatic Interpretation (PDF 844–846)

**Indexicals** (*I*, *today*) are fluents such as $Speaker$, resolved as $T((Speaker = AgentB), Now)$. Commands name the hearer: $S(Command(Speaker, rel(Hearer))) \to VP(rel)$, so *Go to 2 2* is $Command(\exists e\,e\in Go(Hearer,[2,2]))$ — untensed, hence *Be good!*, not *Are good!*

### 22.5.5 Language generation with DCGs (PDF 846–847)

A DCG runs backwards: $S(Loves(John,Mary),words)$ generates $words=[John,loves,Mary]$, though depth-first inference can loop and serious generation uses **systemic grammar**.

### 22.6 Ambiguity and Disambiguation (PDF 847–849)

**Lexical**: *back* as adverb, adjective, noun or verb. **Syntactic**: *I smelled a wumpus in 2,2*, where the $PP$ may modify noun or verb, giving **semantic** ambiguity — "a deadly mistake". **Metonymy** adds a second referent: $\exists m,x,e\ x=Chrysler \wedge e\in Announce(m) \wedge Metonymy(m,x)$. **Metaphor** maps "more is up" onto quantity.

### 22.6.1 Disambiguation (PDF 849–850)

Disambiguation is diagnosis, $\arg\max_{intent} Likelihood(intent \mid words, situation)$, over intents not propositions. **Right association** binds a trailing $PP$ to the rightmost constituent; four models combine — **world**, **mental**, **language**, **acoustic**.

### 22.7 Discourse Understanding (PDF 850)

A **discourse** is any string of language, usually more than one sentence.

### 22.7.1 Reference resolution (PDF 850–851)

**Reference resolution** picks the referent of a pronoun or definite $NP$ (*John flagged down the waiter. He ordered…*), sometimes creating one (*the honeymoon*; *they* = John and Marsha). Constraints: gender, number, reflexivity. The **Hobbs (1978)** algorithm searches backwards, breadth-first: **92%** over **3** genres.

### 22.7.2 The structure of coherent discourse (PDF 851–853)

Sentence order matters (*Go two blocks. Turn right.*):

$$Segment(x) \to S(x) \qquad Segment(CoherenceRelation(x,y)) \to Segment(x)\ Segment(y)$$

**Coherence relations** (Fig. 22.21, after Hobbs 1990) include enable/cause, explanation, ground-figure, evaluation and violated expectation; **focus spaces** (Grosz & Sidner, 1986) are a pushdown stack licensing *the waiter*.

### 22.8 Grammar Induction (PDF 853–855)

**SEQUITUR** induces a grammar generating exactly the input text, enforcing two constraints: no adjacent symbol pair appears twice on a right-hand side, and every rule is used at least twice. **CHILL** learns `Parse(words, query)` by ILP: ~**20%** alone, **70%–85%** with background knowledge.

### 22.9 Summary (PDF 855–856)

"All speech acts are an attempt to get another agent to believe something or do something." Chart parsing is $O(n^3)$; DCG covers case, agreement and meaning; induction generalises poorly.

### Bibliographical and historical notes (PDF 856–859)

Language as action: Wittgenstein (1953), Grice (1957), Austin (1962), Searle (1969). CFGs from Panini (c. 350 B.C.) via Chomsky (1956) and Backus; DCGs from Colmerauer (1975). **Gold (1967)** proved CFGs are not identifiable from strings alone, invoked for innate **universal grammar**.

### Exercises 22.1–22.14 (PDF 860–862)

"Washing Clothes" and its title effect; packed-tree parsers; **Buffalo$_n$** — de Marcken found 121,030,872,213,055,159,681,184,485 sentences of length 200.

## Số liệu & dữ kiện (Numbers & facts)

- PDF **819–862** = book **790–833** ($N-29$); **9** sections; **7** processes (3 speaker, 4 hearer); **4** Chomsky classes.
- $\mathcal{E}_0$: **5** nonterminals, **10** lexical categories; a chart over $n$ words has **$n+1$** vertices; *I feel it* needs **13** edges (**5** complete, **8** incomplete).
- Space $O(kn^2)$, time $O(n^3)$; **4** parses for *Fall leaves fall and spring leaves spring*; $2^n$ conjoined ambiguities; **6** $NP$ forms from 3 agreement × 2 case.
- Hobbs (1978): **92%** over **3** genres. CHILL: **~20%** → **70%–85%**. Vervet calls: **3**. WordNet: ~**100,000** entries.

## Ngoại lệ & cảnh báo (Exceptions & warnings)

- $\mathcal{E}_0$ **overgenerates** (*Me go Boston*) and **undergenerates** (*I think the wumpus is smelly*); no case, agreement, capitals or punctuation.
- Its grammar "is not context-free" once case is honoured; augmenting forfeits $O(n^3)$ — "NP-complete or even undecidable".
- Top-down parsing loops on left recursion; the chart parser is a **recognizer**; a packed forest cannot pack $O(n!)$ association (Maxwell & Kaplan, 1995).
- Questions lie outside the grammar; commands carry no tense; metonymy and metaphor need probabilistic reasoning.
- Extraction: $\mathcal{E}_0$ prints as `lo`; Fig. 22.12's subcat column is scrambled [KHÔNG RÕ]; the $S(n)$ line lost "$A(n)\,B(n)$" [KHÔNG RÕ].

## Nguồn gốc (Provenance)

Single source: `raw/book/chapters/22_communication.md` (Chapter 22, PDF 819–862 / book 790–833), read in full (2263 lines). Quotations are verbatim (OCR normalised); reconstructions flagged **[KHÔNG RÕ]**.

## Chủ đề liên quan (Related)

- [08 — First-Order Logic](08_first_order_logic.md): terms, predicates, quantifiers, $\lambda$-notation — the language of §22.5.
- [23 — Probabilistic Language Processing](23_probabilistic_language_processing.md): PCFGs and statistical disambiguation, the sequel to §22.3 and §22.6.
- [09 — Inference in FOL](09_inference_fol.md): Horn clauses and backward/forward chaining = top-down/bottom-up parsing.
