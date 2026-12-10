---
source: sinz_2005_cnf_cardinality.md
topics: [references, thư mục tham khảo, trích nguyên văn]
last_processed: 2026-12-10
---

# Thư mục tham khảo — 06_Sinz_CNF_cardinality

> **Trích nguyên văn** phần tham khảo/bibliography từ bản trích xuất thô (trang PDF 5–5).
> Mục đích: bảo đảm **không bỏ sót metadata** (tên tác giả, năm, tạp chí, trang, DOI, URL).
> References (bài báo CP 2005)

### Trang PDF 5

5
decide the encoding. In our comparison we have included the na¨ıve encoding (men-
tioned in the introduction) and the encodings of Bailleux&Boufkhad and Warners.
Table 1. Comparison of different encodings for ≤k (x1, . . . , xn).
Encoding #clauses #aux. vars decided
Na¨ıve
` n
k+1
´
0 immediately
Sequential unary counter (LTn,k SEQ) O(n · k) O(n · k) by unit prop.
Parallel binary counter (LTn,k PAR) 7n − 3⌊log n⌋ − 6 2n − 2 by search
Bailleux & Boufkhad [3] O(n2) O(n · log n) by unit prop.
Warners [4] 8n 2n by search
With respect to the number of clauses required, our encoding LTn,k PAR is the best, as
can be seen from Table 1; however, it requires search to check whether the constraint is
fulﬁlled or not. Among the encodings requiring no search is that of Bailleux&Boufkhad
and our LTn,k SEQ encoding. The latter performs better for small values of k, whereas the
former is better for large bounds.
Considering optimality of clausal encodings for ≤k (x1, . . . , xn), we have shown
elsewhere that for all n ∈ N and all k with 0 ≤ k < n − 1, each clausal (CNF)
encoding of ≤k (x1, . . . , xn) requires at least n clauses. Such a proof touches the realm
of Boolean function complexity [8]. It might be an interesting topic for future research
to see in how far results from this ﬁeld are transferrable to the area of minimal clausal
encodings. We think that looking for improved lower bounds is worthwhile and still
expect much room for improvement here. Moreover, an experimental evaluation of the
different encodings should be of great practical value.
References
1. K¨uchlin, W., Sinz, C.: Proving consistency assertions for automotive product data manage-
ment. J. Automated Reasoning 24 (2000) 145–163
2. Cabon, B., de Givry, S., Lobjois, L., Schiex, T., Warners, J.P.: Radio link frequency assign-
ment. Constraints 4 (1999) 79–89
3. Bailleux, O., Boufkhad, Y.: Efﬁcient CNF encoding of boolean cardinality constraints. In
Rossi, F., ed.: 9th Intl. Conf. on Principles and Practice of Constraint Programming (CP 2003).
Volume 2833 of Lecture Notes in Computer Science., Springer (2003) 108–122
4. Warners, J.P.: A linear-time transformation of linear inequalities into conjunctive normal form.
Inf. Process. Lett. 68 (1998) 63–69
5. Tseitin, G.S.: On the complexity of derivation in propositional calculus. In Slisenko, A.O.,
ed.: Studies in Constructive Mathematics and Mathematical Logic. (1970) 115–125
6. Jackson, P., Sheridan, D.: The optimality of a fast CNF conversion and its use with SAT. Tech-
nical Report APES-82-2004, APES Research Group (2004) Available from http://www.dcs.st-
and.ac.uk/ apes/apesreports.html.
7. Muller, D.E., Preparata, F.P.: Bounds to complexities of networks for sorting and for switch-
ing. J. ACM 22 (1975) 195–201
8. Wegener, I.: The Complexity of Boolean Functions. Wiley-Teubner (1987)
