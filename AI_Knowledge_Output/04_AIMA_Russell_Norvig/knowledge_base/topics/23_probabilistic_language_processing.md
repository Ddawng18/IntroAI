---
source: AIMA 2nd ed., Ch. 23 "Probabilistic Language Processing" (PDF 863–891 = book 834–862; book = PDF − 29)
topics: [probabilistic language models, n-grams, smoothing, perplexity, segmentation, PCFG, inside-outside, Chomsky normal form, probabilistic parsing, CYK, information retrieval, naive Bayes, TF-IDF, vector space model, inverted index, precision, recall, ROC, clustering, information extraction, FASTUS, machine translation, interlingua, IBM Model 3, fertility, alignment, EM]
last_processed: 2026-12-09
---

# 23 — Probabilistic Language Processing (Xử lý ngôn ngữ xác suất)

Raw: `raw/book/chapters/23_probabilistic_language_processing.md`.

## Bản đồ tiết mục (Section map)

| Mục | Tiêu đề | Tóm tắt | Trang PDF |
|---|---|---|---|
| 23 | Probabilistic Language Processing | Corpus statistics | 863 |
| **23.1** | Language models | Distribution over strings | 863–865 |
| 23.1a | Unigram/bigram/trigram | $n-1$ words | 863–864 |
| 23.1b | Smoothing | Add-one; interpolation | 864 |
| 23.1c | Perplexity | Branching factor | 864–865 |
| 23.1d | Segmentation | Viterbi lattice | 865–866 |
| 23.1e | Probabilistic CFGs | Probabilistic rules | 865–867 |
| — | Probabilistic parsing (CYK) | In §23.1 | 866–868 |
| 23.1f | Learning PCFG probabilities | Counting; EM | 868 |
| 23.1g | Learning rule structure | CNF; merging | 869 |
| **23.2** | Information Retrieval | Relevant documents | 869–871 |
| 23.2a | Boolean keyword model | Boolean features | 870 |
| 23.2b | Language modeling | Odds ratio; ranking | 870–871 |
| 23.2c | Bag of words | Query likelihood | 871–872 |
| 23.2d | Evaluating IR | Precision, recall, ROC | 872–873 |
| 23.2e | Refinements | Stemming, synonyms | 873 |
| 23.2f | Presentation | Feedback; clustering | 874–875 |
| 23.2g | Implementation | Index; vector space | 875–877 |
| **23.3** | Information Extraction | Database slots | 877 |
| 23.3a | Attribute-based, regexes | One object | 877–878 |
| 23.3b | Relational, FASTUS | Five stages | 878–879 |
| **23.4** | Machine Translation | Source → target | 879–882 |
| 23.4a | Architectures | Interlingua vs transfer | 881–882 |
| 23.4b | Statistical MT | Bayes over sentences | 882–884 |
| 23.4c | IBM Model 3 | Fertility, offset | 884–885 |
| 23.4d | Learning MT | Alignment + EM | 885–886 |
| **23.5** | Summary | Six points | 886–887 |
| — | Bibliographical notes | Markov to IBM | 887–890 |
| — | Exercises | 23.1–23.11 | 889–891 |

## Tóm tắt (Summary)

Chapter 22 gave a logical model (CFG/DCG: in or out). The **corpus-based** approach replaces it: a corpus is a large text collection, "the billions of pages that make up the World Wide Web", and statistically trained models suffice because "the volume of data more than makes up for the simpler language model". Order: language models (§23.1), retrieval (§23.2), extraction (§23.3), translation (§23.4).

## Nội dung chi tiết (Detailed content)

### 23.1a n-gram models (PDF 863–864)

"A probabilistic language model defines a probability distribution over a (possibly infinite) set of strings." Unigram: $\prod_iP(w_i)$; bigram: $P(w_i|w_{i-1})$; trigram:

$$P(w_i|w_{i-2}w_{i-1}) \tag{23.1}$$

Random samples improve with order, as do their probabilities ($10^{-X}>10^{-Y}>10^{-Z}$; **[KHÔNG RÕ: ba số mũ bị lỗi trích xuất]**).

### 23.1b Smoothing (PDF 864)

~15,000 types → $15{,}000^2\approx225$M bigrams, "at least 99.8% … a count of zero". Add-one ($N$ words, $B$ bigrams):

$$\hat P=\frac{c+1}{N+B} \tag{23.2}$$

Interpolation:

$$P(w_i|w_{i-2}w_{i-1})=c_3P(w_i|w_{i-2}w_{i-1})+c_2P(w_i|w_{i-1})+c_1P(w_i),\;\;c_3+c_2+c_1=1 \tag{23.3}$$

### 23.1c Perplexity (PDF 864–865)

Test-corpus probability ("the higher the better"); underflow forces $PP=P(w_1...w_N)^{-1/N}$ (**[KHÔNG RÕ: công thức in bị mất khi trích xuất]**); lower is better; a uniform $1/k$ model has perplexity $k$, the "average branching factor".

### 23.1d Segmentation (PDF 865–866)

"Finding the word boundaries in a text with no spaces": "Itiseasytoreadwordswithoutspaces" yields to a unigram model with `best[i] ← max(P[word] × best[i − w])`; $P(\text{"without"})=0.0004$ beats $0.005\times0.0008=0.000004$ for "with out" 100:1.

### 23.1e Probabilistic context-free grammars (PDF 865–867)

A PCFG "consists of a CFG wherein each rewrite rule has an associated probability. The sum of the probabilities across all rules with the same left-hand side is 1" (aka **SCFG**). $P(\text{words})$ is the **sum over parse trees**; a tree's probability the **product of its rules**:

| Rule (Fig. 23.2) | $P$ | Rule | $P$ |
|---|---|---|---|
| NP → Article Noun | 0.50 | Noun → wumpus | 0.15 |
| NP → Pronoun/Name/Noun/NP PP | .10/.10/.20/.10 | Verb → smells | 0.10 |
| VP → Verb/VP NP/VP PP | .60/.20/.20 | Article → every/the/a | .05/.30/.35 |
| PP → Preposition NP | 1.00 | Preposition → to/in/on | .30/.25/.05 |

"Every wumpus smells" has one parse: $1.0\times0.5\times0.05\times0.15\times0.60\times0.10=0.000225$. Defects: **context-free**, so banana/bandanna differ only through the noun — repaired by a **lexicalized PCFG** conditioned on the phrase **head**; and PCFGs over-reward short sentences (WSJ: ~25 words).

### Probabilistic parsing: chart, Viterbi, A*, CYK (PDF 866–868)

A **chart parser** can enumerate parses, but "if we are interested only in the most probable parse then enumerating the unlikely ones is wasteful": use "a variation of the Viterbi algorithm" or "a best-first search technique (such as A*)". EM uses **inside–outside**, "$O(n^3t^3)$". **[KHÔNG RÕ: chương không nêu tên CYK; quy hoạch động điền bảng của inside–outside chính là sơ đồ CYK — tên này ngoài nguồn.]**

### 23.1f Learning PCFG probabilities (PDF 868)

With parsed trees "we can create a PCFG just by counting (and smoothing)": NP occurs 100,000 times, 20,000 with children $[NP,PP]$ → NP → NP PP at $20{,}000/100{,}000$. With unparsed text, **EM** alternates E (probability each subsequence comes from each rule) and M; slow, with local maxima and parses "unsatisfying to linguists".

### 23.1g Learning rule structure (PDF 869)

Rule-set space is infinite, so use **Chomsky normal form** ($X\to YZ$, $X\to t$), preserving the language with $n^3+nv$ rules — "effective only for small grammars". **Bayesian model merging** (like SEQUITUR, §22.8) merges per-sentence grammars by minimum description length.

### 23.2 Information Retrieval (PDF 869–871)

IR "is the task of finding documents that are relevant to a user's need for information": collection, query, **result set**, **presentation**; large-scale IR never parses text into a knowledge base.

The **Boolean keyword model** treats each word as a Boolean feature; flaws: one-bit relevance, unfamiliar syntax, hard query formulation. The probabilistic route uses $P(R{=}r|D,Q)$ and the **probability ranking principle** — "if we have to present the result set as an ordered list, we should do it in decreasing probability of relevance":

$$\frac{P(r|D,Q)}{P(\lnot r|D,Q)}=\frac{P(Q|D,r)}{P(Q|D,\lnot r)}\cdot\frac{P(r|D)}{P(\lnot r|D)} \tag{23.4}$$

assuming independence when irrelevant, so $P(D,Q)$ cancels. The last factor is query-independent quality: citations, hyperlinks, age.

### 23.2c Bag of words, naive Bayes, TF-IDF (PDF 871–872)

Documents get a unigram model, "also known as the bag of words model in IR, because what matters is the frequency of each word in the document, not their order" — "a naive Bayes model of the query":

$$P(Q|D,r)=\prod_jP(Q_j|D,r) \tag{23.5}$$

**TF-IDF**: **[KHÔNG RÕ: chương không nêu TF-IDF hay inverse document frequency; trọng số trong nguồn là xác suất unigram và tích vô hướng vector đếm thô.]**

### 23.2d Evaluating IR (PDF 872–873)

**Precision** = "the proportion of documents in the result set that are actually relevant" (30/(30+10)=.75; false-positive .25); **recall** = "the proportion of all the relevant documents … in the result set" (30/(30+20)=.60; false-negative .40). Web recall is uncomputable. The **ROC curve** summarises the trade-off by area; web users prefer **reciprocal rank** or **time to answer**.

### 23.2e IR refinements (PDF 873)

**Case folding**; **stemming** ("couches" → "couch") gives "a small increase in recall (on the order of 2% for English)" but hurts precision ("stocking" → "stock"). **Synonyms** ("sofa") risk precision (footballer Tim Couch): "languages abhor absolute synonymy just as nature abhors a vacuum" (Cruse, 1986). Plus bigrams, **spelling correction**, **metadata**.

### 23.2f Presentation of result sets (PDF 874–875)

Ranking ignores **utility**: a duplicate of the top document is equally relevant but useless. **Relevance feedback** is "one of the most powerful ways to improve" performance. Results may be a labelled tree: **document classification** into a fixed taxonomy, or **document clustering** per query. Classification is supervised (decision trees; boosted trees, naive Bayes, SVMs: 90–98% accuracy). **Agglomerative** clustering merges the closest pair repeatedly ($O(n^2)$); **k-means** ($O(n)$) is often less accurate.

### 23.2g Implementing IR (PDF 875–877)

**Lexicon** (word → index location) and **inverted index** with **hit lists** — "the traditional term". **Stop words** ("the", "of", "to") are dropped unless phrases are needed. Practice prefers the **vector space model**: documents and query as frequency vectors, relevance = nearest neighbour by **dot product** (cosine). Web engines run ~3000× TREC scale over $k$ machines with $n$ copies.

### 23.3 Information Extraction (PDF 877–879)

IE "is the process of creating database entries by skimming a text and looking for occurrences of a particular class of object or event and for relationships among those objects and events".

**Attribute-based** systems assume one object: "17in SXGA Monitor for only $249.99" → $\exists m\,\text{ComputerMonitors}(m)\wedge\text{Price}(m,\$(249.99))\wedge\text{Resolution}(m,1280\times1024)$. **Regular expressions** extract such fields — `\$[0-9]+(\.[0-9][0-9])?` — with matches resolved by priority ("our price:") or a heuristic (lowest price within 50% of the highest).

**Relational** systems (**FASTUS**) emit $\exists e\,\text{JointVentures}(e)\wedge\text{Product}(e,\text{"golf clubs"})\wedge\text{Date}(e,\text{"Friday"})$ as **cascaded finite-state transducers** in five stages: tokenization; complex words via `CapitalizedWord ("Company"|"Co"|"Inc"|"Ltd)`; noun/verb groups; complex phrases (`Company+ Setup JointVenture ("with" Company+)?`, first template-filling stage); structure merging. IE works only for restricted domains.

### 23.4 Machine Translation (PDF 879–882)

MT "is the automatic translation of text from one natural language (the source) to another (the target)". Uses: **rough translation**; **restricted-source** (TAUM-METEO weather reports, "highly stylized and regular"); **pre-edited** ("Caterpillar English"); **literary**, "currently beyond the state of the art".

A representation "that makes all the distinctions necessary for a set of languages is called an **interlingua**"; French forces "you" → "vous" or "tu".

### 23.4a MT architectures (PDF 881–883)

**Interlingua** systems analyse into a neutral representation then generate: brittle, but $n$ languages cost $O(n)$ instead of $O(n^2)$. **Transfer** systems apply rules at lexical, syntactic or semantic level; sentence-to-sentence transfer is **memory-based** and "will always generate some output".

### 23.4b Statistical machine translation (PDF 882–884)

SMT maximises over a bilingual corpus (**Hansard**: EU documents in 11 languages):

$$\hat F=\arg\max_FP(E|F)P(F) \tag{23.6}$$

$P(F)$ is the **language model**, $P(E|F)$ the **translation model**. With 100 million French sentences "Clique ici" occurs 50,000 times → $P=.0005$, but most counts are zero, so a bigram model is used, e.g. $P(\text{Eiffel}|\text{tour})=.02$ (**[KHÔNG RÕ: công thức bigram cho $f_1...f_n$ bị mất trong raw]**).

**IBM Model 3** starts from $P(E|F)=\prod_iP(E_i|F_i)$, broken by word order ("brown dog" = "chien brun") and one-to-many ("home" = "à la maison"), then adds **fertility**: "a word with fertility $n$ gets copied over $n$ times, and then each of those $n$ copies gets translated independently", $P(\text{Fertility}=n|\text{word}_F)$; plus an **offset** model $P(\text{Offset}=o|\text{pos},\text{len}_E,\text{len}_F)$, word-independent to save parameters. Offsets `0 +1 −1 +1 −1 0 0` turn "Le chien brun n' est pas allé à la maison" into "The brown dog did not go home".

### 23.4d Learning MT probabilities (PDF 885–886)

Four parameter sets — language model, fertility, word choice $P(\text{word}_E|\text{word}_F)$, offset — "millions of parameters". Pipeline: segment sentences (~98%); estimate the French bigram model; align sentences 1:1/1:2/2:2 at 90–99% from lengths alone; initial fertility $n/m$; initial word choice and offsets; refine by **EM**, hidden variable = **word alignment vector**. Search uses "a version of A*" (Germann et al., 2001).

### 23.5 Summary (PDF 886–887)

n-grams recover "a surprising amount of information"; PCFGs ease learning and disambiguation; IR works on bags of words; IE adds limited syntax/semantics; MT spans full analysis to word statistics.

## Số liệu & dữ kiện

| Fact | Value | Page (PDF) |
|---|---|---|
| Book lexicon/bigrams | 15,000 words; $\approx225$M pairs; ≥99.8% zero | 864 |
| PCFG parse | $1.0\cdot0.5\cdot0.05\cdot0.15\cdot0.60\cdot0.10=0.000225$ | 867 |
| TREC | 750,000 docs, 2 GB; 500,000-word lexicon, 7–10 MB; 324→83 MB; phrases 1,200→600 MB | 876 |
| IR Fig. 23.4 | Ch23 $N=12{,}574$, $1.2\times10^{-11}$; Ch22 $0$/$1.7\times10^{-15}$ | 871–872 |
| Query cost | $O(H+R\log R)$; $O(nH+R\log R)$; 26% single-word | 876 |

## Ngoại lệ & cảnh báo

- **TF-IDF and CYK are absent from the source text**; both are flagged `[KHÔNG RÕ]` and never attributed to the book. IR weights here are unigram probabilities and raw count vectors; the most-probable-parse routine is a Viterbi variation / inside–outside, never named CYK.
- PCFGs are **context-free** and **over-reward short sentences**; lexicalisation repairs this partly. **Add-one smoothing is dubious**; **inside–outside** is cubic-time with local maxima; CNF and merging work only for small grammars.
- Unsmoothed MLE gives **zero probability** to documents missing a query word, so they never rank; stemming/synonyms buy ~2% recall with precision loss.
- IBM Model 3's fertility/offset are "dubious" by the book's own admission: "a mediocre translation model can be saved by a good French language model."

## Nguồn gốc (Provenance)

- Raw read in full (1,531 lines): `knowledge_base/raw/book/chapters/23_probabilistic_language_processing.md` — PDF 863–891 = book 834–862 (`## [trang N]`; book = PDF − 29).
- Covered: intro, §23.1a–g, §23.2a–g, §23.3a–b, §23.4a–d, §23.5, notes (887–890), exercises (889–891).

## Chủ đề liên quan (Related)

- [22_communication.md](22_communication.md) — CFG/DCG, semantic grammars, full syntactic–semantic analysis: the model replaced here.
- [14_probabilistic_reasoning.md](14_probabilistic_reasoning.md) — Bayes' rule, conditional independence, naive Bayes, reused in §23.2 and §23.4.
