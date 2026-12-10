---
source: AIMA 2nd edition, Chapter 8 "First-Order Logic", PDF pp.269-300 (book pp.240-271); raw file 08_first_order_logic.md
topics: [first-order logic, representation languages, ontological commitment, syntax and semantics, quantifiers, equality, kinship domain, Peano axioms, set theory, lists, wumpus world, knowledge engineering, electronic circuits]
last_processed: 2026-12-09
---

# Chương 8 — First-Order Logic (Logic bậc nhất)

## Bản đồ tiết mục (Section map)

Page numbers are **PDF pages** (book page = PDF page − 29). The book prints numbers only for sections 8.1–8.5; the third-level numbers below (8.2.1, 8.3.2, 8.4.2a …) are assigned by this digest in reading order, and the heading text itself is quoted as printed.

| # | Section / heading (as printed) | One-line summary | PDF p. | Book p. |
|---|---|---|---|---|
| — | Chapter 8 opening: "In which we notice that the world is blessed with many objects…" | Why propositional logic is too puny; roadmap 8.1–8.4 | 269 | 240 |
| 8.1 | Representation Revisited | What a representation language must be: declarative, compositional, expressive, context-independent, unambiguous | 270 | 241 |
| 8.1 | (cont.) Objects, relations, functions; ontological vs. epistemological commitment; Figure 8.1 | FOL commits to objects + relations; five logics compared | 271–273 | 242–244 |
| 8.2 | Syntax and Semantics of First-Order Logic | Models, symbols, interpretations, terms, atomic/complex sentences, quantifiers, equality | 274 | 245 |
| 8.2.1 | Models for first-order logic | Domain, domain elements, tuples, relations as sets of tuples, total functions, Figure 8.2 | 274–275 | 245–246 |
| 8.2.2 | Symbols and interpretations | Constant / predicate / function symbols, arity, intended interpretation, 25 interpretations for two constants | 275–276 | 246–247 |
| 8.2.3 | Terms | Complex term is a complicated name, not a subroutine call; term semantics | 277 | 248 |
| 8.2.4 | Atomic sentences | $Brother(Richard, John)$; truth of an atomic sentence under a model + interpretation | 277 | 248 |
| 8.2.5 | Complex sentences | Connectives with propositional semantics; four true sentences in Figure 8.2's model | 278 | 249 |
| 8.2.6 | Quantifiers | Two standard quantifiers, universal and existential | 278 | 249 |
| 8.2.7 | Universal quantification (∀) | ∀ as conjunction over domain; extended interpretations; the ⇒ vs. ∧ trap | 278–279 | 249–250 |
| 8.2.8 | Existential quantification (∃) | ∃ as disjunction over domain; the ∧ vs. ⇒ trap | 279–280 | 250–251 |
| 8.2.9 | Nested quantifiers | Order of quantification matters; innermost-quantifier rule for repeated variable names | 280–281 | 251–252 |
| 8.2.10 | Connections between ∀ and ∃ | De Morgan rules for quantifiers; only one quantifier is strictly needed | 281 | 252 |
| 8.2.11 | Equality | $=$ as an extra atomic form; "at least two brothers"; $x \neq y$ abbreviation | 282 | 253 |
| 8.3 | Using First-Order Logic | TELL/ASK interface and four domains: kinship, numbers, sets/lists, wumpus | 282 | 253 |
| 8.3.1 | Assertions and queries in first-order logic | Assertions, queries/goals, substitution (binding list) answers such as $\{x/John\}$ | 282–283 | 253–254 |
| 8.3.2 | The kinship domain | Axioms as definitions (Mother, Husband, Male, Parent, Grandparent, Sibling); theorem vs. axiom | 283–285 | 254–256 |
| 8.3.3 | Numbers, sets, and lists | Peano axioms (1 constant, 1 function, 1 predicate, 4 axioms); eight set axioms; Lisp-style list vocabulary | 285–286 | 256–257 |
| 8.3.4 | The wumpus world | Percepts with time, actions as terms, synchronic vs. diachronic, diagnostic vs. causal rules | 287–289 | 258–260 |
| 8.4 | Knowledge Engineering in First-Order Logic | The seven-step process, then a full worked example on digital circuits | 289 | 260 |
| 8.4.1 | The knowledge engineering process | Identify task, assemble knowledge, vocabulary/ontology, encode general knowledge, encode instance, pose queries, debug | 290–291 | 261–262 |
| 8.4.2 | The electronic circuits domain | C1 one-bit full adder: two XOR, two AND, one OR gate | 291–295 | 262–266 |
| 8.4.2a | Identify the task | Functionality vs. structure questions; timing/area/power levels need extra knowledge | 291 | 262 |
| 8.4.2b | Assemble the relevant knowledge | Wires and gates; only terminal connections matter; ignore size, shape, color, cost | 292 | 263 |
| 8.4.2c | Decide on a vocabulary | $Type(g)$, $In(n,g)$, $Out(n,g)$, $Connected(t_1,t_2)$, $Signal(t)$, constants 1 and 0 | 292–293 | 263–264 |
| 8.4.2d | Encode general knowledge of the domain | Seven axioms for signals, connectivity and the four gate types | 293–294 | 264–265 |
| 8.4.2e | Encode the specific problem instance | Gate types and twelve $Connected$ facts for C1 | 294 | 265 |
| 8.4.2f | Pose queries to the inference procedure | Three input substitutions for sum = 0 / carry = 1; full input-output table query | 294 | 265 |
| 8.4.2g | Debug the knowledge base | Omit $1 \neq 0$ → only the 000 and 110 input cases give outputs; locate fault at X1 | 295 | 266 |
| 8.5 | Summary | Seven summary points (declarative/compositional/expressive…; commitments; models; symbols; atomic sentences; KB construction) | 295–296 | 266–267 |
| — | Bibliographical and historical notes | Frege 1879 quantifiers, Peano 1889 notation, De Morgan 1864 relations, Löwenheim 1915, Skolem 1920, Tarski 1935/1956, McCarthy 1958, Robinson 1965 | 296–297 | 267–268 |
| — | Exercises 8.1–8.19 | Analogical representations, entailment with $P(a),P(b)$, exactly-one-object sentence, model counting, 11 English→FOL items, family-tree axioms, list axioms, wumpus adjacency bug, four-bit adder | 297–300 | 268–271 |

## Tóm tắt (Summary)

Chapter 8 replaces propositional logic with a language whose models contain **objects** and **relations** rather than bare facts. A model for first-order logic (FOL) is a domain of objects plus the relations and functions over them; an interpretation maps constant, predicate and function symbols onto that model; a sentence is true when the interpretation makes it so in the model. The gain is concision: one axiom, $\forall x\ King(x) \Rightarrow Person(x)$, replaces one propositional rule per object, and $\forall t$ quantification replaces one copy of a sentence per time step.

The chapter first motivates the design constraints on representation languages (declarative, compositional, expressive, context-independent, unambiguous), then defines the syntax (Figure 8.3), the semantics (domain, tuples, extended interpretations), the two quantifiers with their De Morgan duality, and equality. It then applies the language to four domains — kinship, natural numbers (Peano axioms), sets and lists, and the wumpus world — distinguishing diagnostic from causal rules. Finally it presents the seven-step **knowledge-engineering** process and runs it end-to-end on a digital-circuit domain, including a debugging episode that isolates a missing $1 \neq 0$ axiom. Full first-order inference is deliberately postponed to Chapter 9.

## Nội dung chi tiết (Detailed content)

### 8.1 Why a new language: representation revisited (PDF 269–273)

Programming languages are the largest class of formal languages in use, but they represent *computational processes*; data structures can represent facts (a $4 \times 4$ array for the wumpus world, `World[2,2] ← Pit`) yet they are **ad hoc** and, more importantly, lack any general mechanism for deriving facts from facts — every update is a domain-specific procedure written by the programmer. This *procedural* approach contrasts with the *declarative* nature of logic, where knowledge and inference are separate and inference is domain-independent. A second drawback of program data structures and of databases is the lack of any easy way to express partial information — "there is a pit in [2,2] or [3,1]", or "if the wumpus is in [1,1] then he is not in [2,2]".

Propositional logic is declarative, handles partial information through $\vee$ and $\neg$, and is **compositional**: "the meaning of a sentence is a function of the meaning of its parts", so $S_{1,4} \wedge S_{1,2}$ is related to the meanings of $S_{1,4}$ and $S_{1,2}$ and cannot mean that France and Poland drew 1–1. Its failing is expressiveness: it needs a separate breeze/pit rule per square.

Natural language is expressive but unsuitable as a representation: it is a medium for **communication** rather than pure representation (the meaning of "Look!" depends on context), it is noncompositional ("Then she saw it"), and it is ambiguous. Pinker (1995) is quoted: "When people think about spring, surely they are not confused as to whether they are thinking about a season or something that goes boing — and if one word can correspond to two thoughts, thoughts can't be words." The book's strategy is therefore to keep the foundation of propositional logic (declarative, compositional, context-independent, unambiguous semantics) and borrow from natural language the representational ideas of **objects**, **relations**, **functions** and **properties**.

Objects: people, houses, numbers, theories, Ronald McDonald, colors, baseball games, wars, centuries. Relations: unary relations (properties) such as red, round, bogus, prime, multistoried, and n-ary relations such as brother of, bigger than, inside, part of, has color, occurred after, owns, comes between. Functions: father of, best friend, third inning of, one more than, beginning of. Worked paraphrases: "One plus two equals three" (objects one, two, three, one plus two; relation equals; function plus); "Squares neighboring the wumpus are smelly" (objects wumpus, squares; property smelly; relation neighboring); "Evil King John ruled England in 1200" (objects John, England, 1200; relation ruled; properties evil, king).

**Ontological commitment** is what a language assumes about the nature of reality; **epistemological commitment** is the possible states of knowledge about each fact. Figure 8.1 (PDF 273) is reproduced below.

| Language | Ontological commitment (what exists in the world) | Epistemological commitment (what an agent believes about facts) |
|---|---|---|
| Propositional logic | facts | true / false / unknown |
| First-order logic | facts, objects, relations | true / false / unknown |
| Temporal logic | facts, objects, relations, times | true / false / unknown |
| Probability theory | facts | degree of belief $\in [0,1]$ |
| Fuzzy logic | facts with degree of truth $\in [0,1]$ | known interval value |

Temporal logic gives times first-class status (points or intervals, ordered); higher-order logic views relations and functions as objects, so one can quantify over relations and define transitivity — and it is *strictly* more expressive than FOL, since some higher-order sentences cannot be expressed by any finite number of first-order sentences. In fuzzy logic facts have a degree of truth between 0 and 1 ("Vienna is a large city" might be true to degree 0.6); the degree of belief of probability theory must not be confused with the degree of truth of fuzzy logic, and some fuzzy systems allow uncertainty about degrees of truth.

### 8.2 Syntax and semantics (PDF 274–282)

**Models.** A model for FOL has objects. The **domain** is the set of objects; its members are **domain elements**. Figure 8.2's model has five: Richard the Lionheart (King of England 1189–1199), his younger brother the evil King John (ruled 1199–1215), the left legs of Richard and John, and a crown. A relation is just the set of **tuples** of objects that are related; thus the brotherhood relation is

$$\{\langle Richard\ the\ Lionheart, King\ John\rangle,\ \langle King\ John, Richard\ the\ Lionheart\rangle\}$$

and "on head" contains the single tuple $\langle the\ crown, King\ John\rangle$. The model also has unary relations (properties): *person* is true of Richard and John, *king* only of John (Richard is dead at this point), *crown* only of the crown. Each person has exactly one left leg, so the unary function *left leg* maps Richard the Lionheart to Richard's left leg and King John to John's left leg. Strictly, models require **total functions**: the crown must have a left leg, and so must each left leg. The technical solution is an additional "invisible" object that is the left leg of everything that has no left leg, including itself; as long as nothing is asserted about the left legs of things that have no left legs, this is of no import.

**Symbols and interpretations.** Constant symbols stand for objects, predicate symbols for relations, function symbols for functions; by convention these begin with uppercase letters (Richard, John, Brother, OnHead, Person, King, Crown, LeftLeg). Each predicate and function symbol carries an **arity** fixing its number of arguments. An **interpretation** specifies which objects, relations and functions the symbols refer to; the **intended interpretation** maps Richard to Richard the Lionheart, John to King John, Brother to the brotherhood relation, OnHead to the on-head relation, Person/King/Crown to the corresponding sets, and LeftLeg to the left-leg function. Many other interpretations exist: with five objects there are 25 possible interpretations just for the constants Richard and John. Not every object need have a name (the crown and the legs are unnamed under the intended interpretation) and one object may have several names.

Truth of a sentence is determined by a *model* plus an *interpretation*, so entailment and validity are defined over all models and all interpretations. Since domain sizes may be unbounded (integers, reals), the number of models and interpretations is unbounded, and model enumeration — which works for propositional logic — is not an option for FOL. [KHÔNG RÕ: the exact count of interpretation-model combinations "for a domain with five objects" is missing from the extraction (see Exercise 8.5); the text only states there are "roughly … combinations".]

**Grammar (Figure 8.3, book p.247, Backus-Naur form).** The book gives the syntax of first-order logic *with equality*; the extraction is partly garbled, so the connectives line is reconstructed from the surrounding text and from Chapter 7's operator-precedence remarks `[reconstructed]`:

```
Sentence       →   AtomicSentence
               |   (Sentence Connective Sentence)
               |   Quantifier Variable,... Sentence
               |   ¬Sentence

AtomicSentence →   Predicate(Term,...) | Term = Term

Term           →   Function(Term,...)
               |   Constant
               |   Variable

Connective     →   ⇒ | ∧ | ∨ | ⇔

Quantifier     →   ∀ | ∃

Constant       →   A | X1 | John | ...
Variable       →   a | x | s | ...
Predicate      →   Before | HasColor | Raining | ...
Function       →   Mother | LeftLeg | ...
```

The syntax is strict about parentheses; the parenthesis and operator-precedence comments of page 205 apply equally here.

**Terms.** A term refers to an object; constants are terms, but it is not always convenient to name every object, so function symbols build complex terms: $LeftLeg(John)$. A complex term "is just a complicated kind of name. It is not a 'subroutine call' that 'returns a value.'" There is no LeftLeg subroutine; we can state that everyone has a left leg and deduce that John has one without ever defining LeftLeg — which cannot be done with subroutines. A term with no variables is a **ground term**. Semantics: for $f(t_1,\ldots,t_n)$, $f$ refers to some function $F$, the argument terms refer to objects $d_1,\ldots,d_n$, and the whole term refers to $F(d_1,\ldots,d_n)$.

**Atomic sentences.** A predicate symbol followed by a parenthesized list of terms: $Brother(Richard, John)$ states that Richard the Lionheart is the brother of King John. Complex terms may be arguments: $Married(Father(Richard), Mother(John))$. An atomic sentence is true in a model under an interpretation iff the relation referred to by the predicate holds among the objects referred to by the arguments. The book adopts the argument-ordering convention that $P(x,y)$ is read "x is a P of y". Lambda-expressions (e.g. $(\lambda x\ x \times x)$) can be used as function or predicate symbols; they add no formal expressive power because any sentence containing one can be rewritten by plugging in the arguments.

**Complex sentences.** Connectives keep propositional semantics. Four sentences true in Figure 8.2's model under the intended interpretation: $\neg Brother(LeftLeg(Richard), John)$; $Brother(Richard, John) \wedge Brother(John, Richard)$; $King(Richard) \vee King(John)$; $\neg King(Richard) \Rightarrow \neg King(John)$.

**Universal quantification.** "All kings are persons" is $\forall x\ King(x) \Rightarrow Person(x)$. $x$ is a **variable** (lowercase by convention), a term by itself, and may be a function argument ($LeftLeg(x)$). $\forall x\ P$ is true under an interpretation iff $P$ is true in **all extended interpretations** that assign $x$ a domain element. With five objects this means the sentence is equivalent to asserting the five instances, e.g. "King John is a king ⇒ King John is a person". Because the implication is true whenever its premise is false, the four instances about legs and the crown are true but say nothing about their personhood — "the truth-table entries for ⇒ turn out to be perfect for writing general rules with universal quantifiers". A common mistake, "made frequently even by diligent readers who have read this paragraph several times", is to use $\wedge$: $\forall x\ King(x) \wedge Person(x)$ asserts that everything is a king and a person.

**Existential quantification.** "King John has a crown on his head" is $\exists x\ Crown(x) \wedge OnHead(x, John)$, pronounced "There exists an $x$ such that…". $\exists x\ P$ is true iff $P$ is true in at least one extended interpretation. The sentence is still true in a model where John wears two crowns — consistent with the English. $\wedge$ is the natural connective with $\exists$; using $\Rightarrow$ gives a very weak statement: $\exists x\ Crown(x) \Rightarrow OnHead(x, John)$ is satisfied by any model containing an object that is not a crown, because the implication's premise is false. The variant $\exists!$ ("there exists exactly one") is expressible with equality.

**Nested quantifiers.** "Brothers are siblings": $\forall x\forall y\ Brother(x,y) \Rightarrow Sibling(x,y)$. Consecutive same-type quantifiers collapse: $\forall x,y\ Sibling(x,y) \Leftrightarrow Sibling(y,x)$. Mixtures: "Everybody loves somebody" is $\forall x\exists y\ Loves(x,y)$; "There is someone who is loved by everyone" is $\exists y\forall x\ Loves(x,y)$. Order therefore matters, and parentheses make it clearer: $\forall x(\exists y\ Loves(x,y))$ says everyone has the property of loving someone; $\exists y(\forall x\ Loves(x,y))$ says someone has the property of being loved by everybody. When two quantifiers use the same variable name, $\forall x [Crown(x) \vee (\exists x\ Brother(Richard,x))]$, "the variable belongs to the innermost quantifier that mentions it"; equivalently $\exists x\ Brother(Richard,x)$ is a sentence about Richard, so the outer $\forall x$ has no effect. Because this confuses readers, the book always uses different variables. This interference is exactly why the semantics uses extended interpretations rather than substitution of objects for variables (substitution would "capture" the inner $x$).

**Connections between ∀ and ∃ (De Morgan).** Asserting everyone dislikes parsnips is asserting there is no one who likes them:

| Quantified form | Equivalent form |
|---|---|
| $\forall x\ \neg Likes(x, Parsnips)$ | $\neg\exists x\ Likes(x, Parsnips)$ |
| $\forall x\ Likes(x, IceCream)$ | $\neg\exists x\ \neg Likes(x, IceCream)$ |
| $\forall x\ \neg P$ | $\neg\exists x\ P$ |
| $\neg\forall x\ P$ | $\exists x\ \neg P$ |
| $\neg\exists x\ P$ | $\forall x\ \neg P$ |
| $\exists x\ \neg P$ | $\neg\forall x\ P$ |

∀ is a conjunction over the universe and ∃ a disjunction, so they obey De Morgan's rules; only one quantifier is strictly needed, but readability wins over parsimony.

**Equality.** $=$ makes an atomic sentence from two terms: $Father(John) = Henry$ says the two terms refer to the same object. With negation it says two terms are *not* the same: Richard has at least two brothers is

$$\exists x,y\ Brother(x, Richard) \wedge Brother(y, Richard) \wedge \neg(x = y).$$

Without $\neg(x=y)$ the sentence is true in Figure 8.2's model where Richard has only one brother, because the extended interpretation assigning both $x$ and $y$ to King John satisfies it. $x \neq y$ abbreviates $\neg(x = y)$.

### 8.3 Using first-order logic (PDF 282–289)

**Assertions and queries.** Sentences are added with TELL — `TELL(KB, King(John))`, `TELL(KB, ∀x King(x) ⇒ Person(x))` — and questions asked with ASK: `ASK(KB, Person(John))` returns true. Questions asked with ASK are **queries** or **goals** (not to be confused with an agent's goal states). Any query logically entailed by the KB should be answered affirmatively. `ASK(KB, ∃x Person(x))` may answer true, which is "neither helpful nor amusing" (like answering "Can you tell me the time?" with "Yes"); a query with existential variables is solved by providing such an $x$, and the standard answer is a **substitution**, or **binding list**, a set of variable/term pairs — here $\{x/John\}$. If more than one answer exists, a list of substitutions is returned.

**Database-style semantics.** The TELL/ASK interface treats the KB as an extensible store of sentences queried by pattern, exactly the operations a deductive database provides, and answers come back as bindings. Two consequences matter for later chapters. First, the KB's semantics is purely model-theoretic — nothing forces distinct names to denote distinct objects, so an agent that *intends* $1 \neq 0$ must say so (this is precisely the bug reproduced in 8.4.2g, and footnote 12 notes that the omission is common because humans assume different names refer to different things, an assumption that logic-programming systems also make). Second, the open-world behaviour of FOL (absence of a fact does not imply its negation) is what distinguishes it from the closed-world databases of Chapter 10; the assumptions that restore database-like behaviour (unique names, domain closure, closed world) are introduced only in Chapter 10.

> Ghi chú của người biên soạn (ngoài nguồn): the heading "Database-style semantics" and the term *open world* are not printed in Chapter 8. This paragraph collects remarks the chapter does make — TELL/ASK as store-and-query, answers as binding lists (p.253–254), the remark that humans and logic-programming systems assume distinct names denote distinct things (footnote 12, p.266) — and states where the missing assumptions are supplied (Chapter 10). Nothing else is claimed about database theory.

**The kinship domain.** Objects are people; unary predicates $Male$, $Female$; binary predicates $Parent$, $Sibling$, $Brother$, $Sister$, $Child$, $Daughter$, $Son$, $Spouse$, $Wife$, $Husband$, $Grandparent$, $Grandchild$, $Cousin$, $Aunt$, $Uncle$; functions $Mother$ and $Father$ (every person has exactly one of each "at least according to nature's design"). The axioms:

$$\forall m,c\ Mother(c) = m \Leftrightarrow Female(m) \wedge Parent(m,c)$$
$$\forall w,h\ Husband(h,w) \Leftrightarrow Male(h) \wedge Spouse(h,w)$$
$$\forall x\ Male(x) \Leftrightarrow \neg Female(x)$$
$$\forall p,c\ Parent(p,c) \Leftrightarrow Child(c,p)$$
$$\forall g,c\ Grandparent(g,c) \Leftrightarrow \exists p\ Parent(g,p) \wedge Parent(p,c)$$
$$\forall x,y\ Sibling(x,y) \Leftrightarrow x \neq y \wedge \exists p\ Parent(p,x) \wedge Parent(p,y)$$

Each sentence is an **axiom**; the kinship axioms are also **definitions** of the form $\forall x,y\ P(x,y) \Leftrightarrow \ldots$, and they "bottom out" at the primitive predicates $Child$, $Spouse$, $Female$. There is not necessarily a unique primitive set — $Parent$, $Spouse$, $Male$ would do as well — and in some domains no clearly identifiable basic set exists. Not all sentences are axioms: siblinghood symmetry, $\forall x,y\ Sibling(x,y) \Rightarrow Sibling(y,x)$, is a **theorem** entailed by the definition. Logically a KB need contain only axioms (theorems add no conclusions), but practically theorems are essential to reduce the computational cost of derivation — otherwise the system rederives everything "rather like a physicist having to rederive the rules of calculus for every new problem". Not all axioms are definitions: some predicates have no complete definition ($Person$ is only partially specified by $\forall x\ Person(x) \Rightarrow \ldots$ and $\forall x\ \ldots \Rightarrow Person(x)$), and some axioms are "just plain facts" such as $Male(Jim)$ and $Spouse(Jim, Laura)$, which describe a problem instance. A missing axiom shows up as an expected answer that does not follow — from $Male(George)$ and $Spouse(George, Laura)$ one expects $Female(Laura)$, which does not follow from the axioms given (Exercise 8.8 asks for the missing axiom).

**Numbers.** Natural numbers need one predicate $NatNum$, one constant $0$ and one function $S$ (successor). The **Peano axioms** define the numbers recursively and constrain the successor:

$$NatNum(0)$$
$$\forall n\ NatNum(n) \Rightarrow NatNum(S(n))$$
$$\forall n\ 0 \neq S(n)$$
$$\forall m,n\ m \neq n \Rightarrow S(m) \neq S(n)$$

so the numbers are $0, S(0), S(S(0)), \ldots$. Addition is defined in terms of $S$:

$$\forall m\ NatNum(m) \Rightarrow +(0,m) = m$$
$$\forall m,n\ NatNum(m) \wedge NatNum(n) \Rightarrow +(S(m),n) = S(+(m,n))$$

In ordinary mathematics $+(m,0)$ is written $m+0$ — **infix** notation, whereas the logic notation used is **prefix**; infix is **syntactic sugar**, an extension that does not change the semantics and can always be desugared. Writing $S(n)$ as $n+1$ turns the second axiom into $\forall m,n\ NatNum(m) \wedge NatNum(n) \Rightarrow (m+1)+n = (m+n)+1$, "addition as repeated application of the successor function". Multiplication, exponentiation, integer division and remainders, and primality follow, so "the whole of number theory (including cryptography) can be built up from one constant, one function, one predicate and four axioms". The Peano axioms also include the principle of induction, a **second-order** sentence, not first-order — a distinction explained in Chapter 9.

**Sets.** Vocabulary as sugar: empty set $\{\}$, unary $Set$, binary $x \in s$ and $s_1 \subseteq s_2$, functions $s_1 \cap s_2$, $s_1 \cup s_2$, and $\{x|s\}$ (adjoin $x$ to $s$). Eight axioms:

1. $\forall s\ Set(s) \Leftrightarrow (s = \{\}) \vee (\exists x,s_2\ Set(s_2) \wedge s = \{x|s_2\})$ — the only sets are the empty set and those made by adjoining something to a set.
2. $\neg\exists x,s\ \{x|s\} = \{\}$ — nothing can be adjoined into the empty set (no way to decompose $\{\}$).
3. $\forall x,s\ x \in s \Leftrightarrow \{x|s\} = s$ — adjoining an element already in the set has no effect. `[reconstructed: the extraction dropped this sentence; the surrounding text "Adjoining an element already in the set has no effect" fixes its content]`
4. $\forall x,s\ x \in s \Leftrightarrow [\exists y,s_2\ (s = \{y|s_2\}) \wedge (x = y \vee x \in s_2)]$ — the only members are the adjoined elements.
5. $\forall s_1,s_2\ s_1 \subseteq s_2 \Leftrightarrow (\forall x\ x \in s_1 \Rightarrow x \in s_2)$.
6. $\forall s_1,s_2\ (s_1 = s_2) \Leftrightarrow (s_1 \subseteq s_2 \wedge s_2 \subseteq s_1)$.
7. $\forall x,s_1,s_2\ x \in (s_1 \cap s_2) \Leftrightarrow (x \in s_1 \wedge x \in s_2)$. `[reconstructed: formula dropped by OCR; the accompanying sentence states it exactly]`
8. $\forall x,s_1,s_2\ x \in (s_1 \cup s_2) \Leftrightarrow (x \in s_1 \vee x \in s_2)$.

**Lists** are like sets but ordered and may repeat elements. Lisp vocabulary: $Nil$ (constant), $Cons$, $Append$, $First$, $Rest$ (functions), $Find$ (predicate, the list analogue of membership) and $List?$. Sugar: $[\,]$ is the empty list, $Cons(x,y)$ with nonempty $y$ is written $[x\,|\,y]$, $Cons(x,Nil)$ is written $[x]$, and $[A,B,C]$ means $Cons(A, Cons(B, Cons(C, Nil)))$. Exercise 8.14 asks for the axioms.

**The wumpus world.** The percept sentence must record the percept *and* the time: $Percept([Stench, Breeze, Glitter, None, None], 5)$ — $Percept$ is a binary predicate and $Stench$ etc. are constants in a list. Actions are terms: $Turn(Right)$, $Turn(Left)$, $Forward$, $Shoot$, $Grab$, $Release$, $Climb$. The agent program builds a query such as $\exists a\ BestAction(a,5)$, which ASK should answer with a binding list such as $\{a/Grab\}$; before acting it TELLs its KB that it is performing a Grab. Perception rules quantify over time — $\forall t,s,g,m,c\ Percept([s, Breeze, g, m, c], t) \Rightarrow Breeze(t)$ and $\forall t,s,b,m,c\ Percept([s, b, Glitter, m, c], t) \Rightarrow Glitter(t)$ — replacing one propositional copy per time step. Reflex behaviour is likewise a quantified implication: from $\forall t\ Glitter(t) \Rightarrow BestAction(Grab,t)$ and $Glitter(5)$ we get $BestAction(Grab,5)$; the rule corresponds to the hard-wired circuit of Figure 7.20, which implicitly quantifies over time. Sentences relating properties of one world state are **synchronic**; sentences reasoning across time are **diachronic** (deferred to Chapter 10).

For the environment, squares are best named by a complex term, the list $[1,2]$ rather than $Square_{1,2}$ (otherwise adjacency of every pair of squares needs an extra fact): $\forall x,y,a,b\ Adjacent([x,y],[a,b]) \Leftrightarrow (a = x+1 \wedge b = y) \vee (a = x-1 \wedge b = y) \vee (a = x \wedge b = y+1) \vee (a = x \wedge b = y-1)$. `[reconstructed: the extraction of this formula is badly corrupted; the four disjuncts are dictated by the surrounding text and by the "adjacent squares" bug of Exercise 8.15]` Pits are not named individually — "there is no reason to distinguish among the pits", as most of us do not name each migrating bird (footnote 9) — so a unary $Pit$ on squares is used; there is exactly one wumpus, so the constant $Wumpus$ plus $Home(Wumpus)$ is better than a predicate and avoids the propositional encoding of "exactly one square contains a wumpus". Location over time is $At(Agent, s, t)$, and $\forall s,t\ At(Agent,s,t) \wedge Breeze(t) \Rightarrow Breezy(s)$ transfers a percept to a square — notice $Breezy$ has no time argument because pits do not move.

Two kinds of synchronic rules deduce pit locations. **Diagnostic rules** go from observed effects to hidden causes: $\forall s\ Breezy(s) \Rightarrow \exists r\ Adjacent(r,s) \wedge Pit(r)$, and the (easily forgotten) negative information $\forall s\ \neg Breezy(s) \Rightarrow \neg\exists r\ Adjacent(r,s) \wedge Pit(r)$; combined they give

$$\forall s\ Breezy(s) \Leftrightarrow \exists r\ Adjacent(r,s) \wedge Pit(r) \tag{8.3}$$

**Causal rules** reflect the assumed direction of causation: a pit causes adjacent squares to be breezy, $\forall s\ Pit(s) \Rightarrow [\forall r\ Adjacent(r,s) \Rightarrow Breezy(r)]$, and if all neighbours of a square are pitless the square is not breezy, $\forall s\ [\forall r\ Adjacent(r,s) \Rightarrow \neg Pit(r)] \Rightarrow \neg Breezy(s)$. The two causal sentences together are logically equivalent to (8.3). `[reconstructed: the first causal formula is missing from the extraction; the lead-in sentence "a pit causes all adjacent squares to be breezy" plus the stated equivalence with (8.3) determine it]` Systems that reason with causal rules are **model-based reasoning** systems; the diagnostic/model-based distinction recurs in medical diagnosis and in Chapter 13. If the axioms correctly and completely describe the world and percept production, any complete inference procedure will infer the strongest possible description of the state, so the designer can concentrate on getting the knowledge right.

### 8.4 Knowledge engineering (PDF 289–295)

**The seven steps.** (1) *Identify the task* — delineate the range of questions the KB will support and the facts available per instance (analogous to the PEAS process of Chapter 2). (2) *Assemble the relevant knowledge* — extract what experts know (**knowledge acquisition**), still informally; for the wumpus world relevance is easy, for VLSI simulation one must decide whether stray capacitances and skin effects matter. (3) *Decide on a vocabulary* of predicates, functions and constants — many style questions (should pits be objects or a unary predicate? is orientation a function or a predicate? should the wumpus's location depend on time?); the resulting vocabulary is the **ontology** of the domain, which fixes what kinds of things exist but not their properties. (4) *Encode general knowledge* — write the axioms, which pins down meaning and often reveals misconceptions requiring a return to step 3. (5) *Encode the specific problem instance* — simple atomic sentences, supplied by sensors for a logical agent or by input data for a disembodied KB. (6) *Pose queries to the inference procedure and get answers* — "this is where the reward is". (7) *Debug the knowledge base* — answers will be correct for the KB as written but seldom the ones expected; missing or too-weak axioms are found where the chain of reasoning stops unexpectedly (e.g. with only one of the two diagnostic pit axioms the agent can never prove the absence of pits), and incorrect axioms are identified because they are false statements about the world, e.g. $\forall x\ NumOfLegs(x,4) \Rightarrow Mammal(x)$, false for reptiles, amphibians and, more important, tables — and unlike a program bug such as `offset = position + 1`, its falsehood can be judged independently of the rest of the KB.

**The electronic circuits domain (C1, a one-bit full adder).** Figure 8.4: the first two inputs are the two bits to be added and the third is a carry bit; the first output is the sum, the second the carry for the next adder; the circuit contains two XOR gates, two AND gates and one OR gate. *Task*: functionality ("does C1 actually add properly?", "if all inputs are high what is the output of A2?") and structure ("what gates are connected to the first input terminal?", "does the circuit contain feedback loops?"), with timing, area, power and cost as further levels needing more knowledge. *Knowledge*: circuits are wires and gates; signals flow along wires into input terminals; each gate produces an output signal; AND/OR/XOR gates have two inputs and NOT has one; all gates have one output; circuits too have input and output terminals. Wires themselves, their paths, junctions, size, shape, color and cost are irrelevant — only terminal connections matter. If the purpose were debugging faulty circuits the wires would belong in the ontology; for timing faults, gate delays; for profitability, cost and speed.

*Vocabulary*: gates are named by constants X1, X2, A1, A2, O1; behaviour depends only on type, so $Type(X1) = XOR$ with constants $XOR$, $OR$, $AND$, $NOT$ (a function rather than a binary predicate $Type(X1, XOR)$ or type predicates such as $XOR(X1)$ — the function semantics already guarantees each gate has one type, saving an axiom). Terminals use functions rather than compound names: $In(1, X1)$, $Out(1, X1)$ — "calling something X1In1 does not make it the first input of X1". Connectivity is $Connected(Out(1,X1), In(1,X2))$. Signal values are objects $1$ and $0$ with $Signal(t)$, which makes "what are all possible values of the signals at the output terminals of C1?" answerable.

*Seven general axioms* (a sign of a good ontology is that very few rules are needed, and of a good vocabulary that each rule is clear and concise):

1. $\forall t_1,t_2\ Connected(t_1,t_2) \Rightarrow Signal(t_1) = Signal(t_2)$
2. $\forall t\ Signal(t) = 1 \vee Signal(t) = 0$ (but not both)
3. $\forall t_1,t_2\ Connected(t_1,t_2) \Leftrightarrow Connected(t_2,t_1)$
4. $\forall g\ Type(g) = OR \Rightarrow (Signal(Out(1,g)) = 1 \Leftrightarrow \exists n\ Signal(In(n,g)) = 1)$
5. $\forall g\ Type(g) = AND \Rightarrow (Signal(Out(1,g)) = 0 \Leftrightarrow \exists n\ Signal(In(n,g)) = 0)$
6. $\forall g\ Type(g) = XOR \Rightarrow (Signal(Out(1,g)) = 1 \Leftrightarrow Signal(In(1,g)) \neq Signal(In(2,g)))$
7. $\forall g\ Type(g) = NOT \Rightarrow Signal(Out(1,g)) \neq Signal(In(1,g))$

*Instance*: $Type(X1)=XOR$, $Type(X2)=XOR$, $Type(A1)=AND$, $Type(A2)=AND$, $Type(O1)=OR$, plus twelve $Connected$ facts (X1out→X2in1, X1out→A2in2, A2out→O1in1, A1out→O1in2, X2out→C1out1, O1out→C1out2, C1in1→X1in1, C1in1→A1in1, C1in2→X1in2, C1in2→A1in2, C1in3→X2in2, C1in3→A2in1).

*Queries*: "What combinations of inputs would cause the first output to be 0 and the second to be 1?" is $\exists i_1,i_2,i_3\ Signal(In(1,C1)) = i_1 \wedge Signal(In(2,C1)) = i_2 \wedge Signal(In(3,C1)) = i_3 \wedge Signal(Out(1,C1)) = 0 \wedge Signal(Out(2,C1)) = 1$, with three substitutions as answers [KHÔNG RÕ: the three substitutions are not present in the extraction]. The full table query binds $i_1,i_2,i_3,o_1,o_2$, returning a complete input-output table — circuit verification, and the same procedure scales to larger systems.

*Debugging*: omit $1 \neq 0$ and "suddenly the system will be unable to prove any outputs for the circuit, except for the input cases 000 and 110". Asking for the outputs of X1 per input pair shows nothing is known for 10 and 01; the XOR axiom applied to X1 reduces $Signal(Out(1,X1)) = 1 \Rightarrow Signal(In(1,X1)) \neq Signal(In(2,X1))$ to $Signal(Out(1,X1)) = 1 \Rightarrow 1 \neq 0$ for inputs 1 and 0, so the missing fact is $1 \neq 0$.

## Số liệu & dữ kiện (Figures & data)

| Item | Value / statement | Source (file, page) |
|---|---|---|
| Model of Figure 8.2 | 5 objects: Richard the Lionheart, King John, Richard's left leg, John's left leg, the crown | 08_first_order_logic.md, PDF 274 |
| Reigns | Richard 1189–1199; John 1199–1215 | PDF 274 |
| Interpretations for two constants | 25 (= $5^2$) possible interpretations over a five-object domain | PDF 276 |
| Interpretation-model combinations for 5 objects | number not recoverable from the extraction (Exercise 8.5) | PDF 276 |
| Abstract syntax productions | 4 alternatives for Sentence; 2 for AtomicSentence; 3 for Term; 4 connectives; 2 quantifiers | PDF 276 |
| Number theory kernel | 1 constant ($0$), 1 function ($S$), 1 predicate ($NatNum$), 4 axioms | PDF 286 |
| Set axioms | 8 numbered axioms | PDF 286 |
| Wumpus percept vector | 5 elements, e.g. [Stench, Breeze, Glitter, None, None] at time 5 | PDF 287 |
| Wumpus action terms | 7 terms: 5 constants (Forward, Shoot, Grab, Release, Climb) plus 2 compound terms (Turn(Right), Turn(Left)) | PDF 287 |
| Knowledge-engineering steps | 7 | PDF 290–291 |
| Circuit C1 | 1-bit full adder: 2 XOR, 2 AND, 1 OR gate; 3 inputs, 2 outputs | PDF 292 |
| Gate types and arities | AND, OR, XOR: 2 input terminals; NOT: 1; all gates: 1 output terminal | PDF 292 |
| Circuit axioms | 7 | PDF 293–294 |
| C1 instance facts | 5 gate-type facts + 12 Connected facts | PDF 294 |
| Debug case | without $1 \neq 0$ only inputs 000 and 110 yield outputs | PDF 295 |
| Exercises | 8.1–8.19; Figure 8.5 family tree; Figure 8.6 four-bit adder | PDF 297–300 |

## Ngoại lệ & cảnh báo (Exceptions & warnings)

- **∀ wants ⇒, ∃ wants ∧.** $\forall x\ King(x) \wedge Person(x)$ and $\exists x\ Crown(x) \Rightarrow OnHead(x,John)$ are the two classic wrong renderings; the first is far too strong, the second nearly vacuous (PDF 279–280).
- **Quantifier order changes meaning.** $\forall x\exists y\ Loves(x,y)$ ("everybody loves somebody") is not $\exists y\forall x\ Loves(x,y)$ ("somebody is loved by everybody") (PDF 281).
- **Repeated variable names bind innermost.** $\forall x[Crown(x) \vee \exists x\ Brother(Richard,x)]$ says nothing about the outer $x$ inside the inner scope; the book always renames (PDF 281).
- **Equality needs an explicit disequality.** $\exists x,y\ Brother(x,Richard) \wedge Brother(y,Richard)$ is true with one brother; $\neg(x=y)$ is required (PDF 282).
- **Total functions.** Every function symbol must have a value for every input tuple; the technical fix is an invisible object that is the left leg of everything lacking one, including itself — harmless as long as nothing is asserted about such legs (PDF 275).
- **Model enumeration does not decide FOL entailment.** Domains may be unbounded, so the number of models and interpretations is unbounded; also, "not all objects need have a name", and several names may denote one object (PDF 276).
- **Missing negative information.** Humans routinely forget to state negative facts such as "no adjacent square has a pit"; conversationally normal, but in a KB it blocks proofs of absence (footnote 10, PDF 288).
- **Different names ≠ different things.** Without $1 \neq 0$ the circuit KB cannot prove most outputs; logic-programming systems likewise assume distinct names denote distinct objects (footnote 12, PDF 295).
- **Axioms vs. theorems vs. definitions.** Theorems add no entailments but cut derivation cost; not every predicate has a complete definition; some axioms are just ground facts (PDF 284–285).
- **Induction is second-order.** The Peano induction principle is not a first-order sentence, which is why Chapter 9 discusses the distinction (footnote 8, PDF 285).
- **Extraction defects (this file).** Garbled or missing formulas: the Figure 8.3 connective line, the set axiom 3 and 7 formulas, the wumpus $Adjacent$ formula, and the first causal pit rule — all reconstructed from context and marked `[reconstructed]`; the count in "roughly … combinations for a domain with five objects" and the three input substitutions of the adder query are marked `[KHÔNG RÕ]`.

## Nguồn gốc (Provenance)

- Primary: AIMA 2nd edition, Chapter 8 "First-Order Logic", book pp.240–271 = PDF pp.269–300, extracted at [raw/book/chapters/08_first_order_logic.md](../raw/book/chapters/08_first_order_logic.md) (page markers `## [trang N]`, PDF page N; book page = N − 29).
- Sections used: 8.1 (PDF 269–273), 8.2 (274–282), 8.3 (282–289), 8.4 (289–295), 8.5 Summary (295–296), bibliographical notes (296–297), Exercises (297–300).
- All formulas were re-set from the OCR text; where the extraction lost a formula the reconstruction is explicitly flagged. No external source was consulted.
- Footnote numbers cited (8, 9, 10, 12) are the book's own footnotes on the pages given.

## Chủ đề liên quan (Related)

- [Chapter 7 — Logical Agents](07_logical_agents.md) — propositional logic, TELL/ASK, inference, the wumpus KB this chapter generalises (source 04, Chapter 7).
- [Chapter 9 — Inference in FOL](09_inference_fol.md) — how to answer the queries this chapter poses: unification, forward/backward chaining, resolution (source 04, Chapter 9).
- [Chapter 10 — Knowledge Representation](10_knowledge_representation.md) — ontologies, situation calculus, unique-names/closed-world/domain-closure assumptions, general-purpose KBs (source 04, Chapter 10).
- [Glossary (group 4)](../_contrib/glossary_g4.md), [Facts & data (group 4)](../_contrib/facts_g4.md), [Coverage map (group 4)](../_contrib/coverage_g4.md) — shared glossary, data points and coverage map contributed by this group.
- [write-first-order-knowledge-base](../../skill_set/write-first-order-knowledge-base/SKILL.md) — procedure for turning natural-language domain descriptions into verified FOL sentences, based on 8.2–8.4.
