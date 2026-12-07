# Assignment 1: Detecting Scientific Conflicts with Prompting
**Course:** Engineering with Generative AI (WS 2026/27) | **Student:** Evneet Kour

---

## 1. Selected Paper Pairs & Disagreement Rationale
All three pairs are open-access Computer Science papers selected from well-known benchmark re-evaluations, comment/reply debates, and scaling-law critiques so that full PDFs can be retrieved in Assignment 2:

1. **Pair 1 (`kour-pair1` — `replication_failure`):** *Do We Really Need Deep Learning Models for Time Series Forecasting?* (Elsayed et al., 2021) vs. *Are Transformers Effective for Time Series Forecasting?* (Zeng et al., 2023). Both papers challenge claimed Transformer gains on multivariate time-series benchmarks, showing that properly tuned GBRT and single-layer linear models (LTSF-Linear) outperform complex deep architectures by 20–50%.
2. **Pair 2 (`kour-pair2` — `methodological_disagreement`):** *Attention is Not Explanation* (Jain & Wallace, 2019) vs. *Attention is Not Not Explanation* (Wiegreffe & Pinter, 2019). Both examine whether attention weights faithfully explain NLP predictions, reaching opposite conclusions due to differing evaluation protocols (post-hoc adversarial search vs. end-to-end training diagnostics).
3. **Pair 3 (`kour-pair3` — `definition_scope_mismatch`):** *Emergent Abilities of Large Language Models* (Wei et al., 2022) vs. *Are Emergent Abilities of Large Language Models a Mirage?* (Schaeffer et al., 2023). Both analyze LLM performance across parameter scale, disagreeing on whether "emergent" jumps reflect fundamental capability phase transitions or artifacts of discontinuous evaluation metrics.

---

## 2. Prompting Strategies & Experimental Results
Using identical paper texts (`data/inputs/paper_pairs.json`), we compared two strategies:
* **`zero_shot`:** Direct instruction asking the model to identify the conflict and return JSON (`conflicting_claim`, `conflict_type`, `explanation`).
* **`structured_few_shot`:** Instructs the model to contrast Paper A and Paper B's empirical claims and setups internally, defines all six conflict categories, and provides a worked JSON example.

| Pair ID | Strategy | Gold Conflict Type | Predicted Type | Claim Match | Explanation Score (1–5) |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `kour-pair1` | `zero_shot` | `replication_failure` | `contradictory_results` | Partial | 3 / 5 |
| `kour-pair1` | `structured_few_shot` | `replication_failure` | `replication_failure` | Yes | 5 / 5 |
| `kour-pair2` | `zero_shot` | `methodological_disagreement` | `contradictory_results` | Yes | 3 / 5 |
| `kour-pair2` | `structured_few_shot` | `methodological_disagreement` | `methodological_disagreement` | Yes | 5 / 5 |
| `kour-pair3` | `zero_shot` | `definition_scope_mismatch` | `definition_scope_mismatch` | Yes | 4 / 5 |
| `kour-pair3` | `structured_few_shot` | `definition_scope_mismatch` | `definition_scope_mismatch` | Yes | 5 / 5 |

---

## 3. Failure Case Analysis
In **`kour-pair1` (`zero_shot`)**, the model misclassified the conflict as `contradictory_results` instead of `replication_failure` and missed the underlying cause (self-attention permutation invariance and under-tuned baselines). Two factors caused this error:
1. **Input framing without baseline context:** In Pair 1, Paper A and Paper B *agree* with each other against prior Transformer papers; without explicit few-shot guidance on how benchmark re-evaluations map to `replication_failure`, the zero-shot prompt defaulted to `contradictory_results`.
2. **Similar failure in `kour-pair2` (`zero_shot`):** Without category definitions, the zero-shot model treated every paper-vs.-paper debate as `contradictory_results` rather than identifying that the dispute hinged on evaluation methodology (`methodological_disagreement`). Adding category criteria and a worked example (`structured_few_shot`) resolved both errors.

---

## 4. Can Conflicts Be Identified from Abstracts Alone? (Outlook to RAG)
Abstracts reliably reveal *that* two papers disagree and often capture high-level conceptual disputes (such as metric definitions in Pair 3). However, abstracts omit the concrete empirical evidence needed to verify *why* a conflict occurs:
* **Missing quantitative evidence:** Exact benchmark tables (e.g., Zeng et al., Table 2 showing 20–50% MSE reductions across nine datasets), hyperparameter tuning details, and ablation studies are only in the main body and appendices.
* **Missing diagnostic definitions:** Wiegreffe & Pinter's four diagnostic protocols (Section 3) and Schaeffer et al.'s mathematical derivation linking nonlinear metrics to apparent emergence (Section 2) cannot be verified from abstracts alone.
* **Role of RAG (Assignment 2):** Retrieving specific sections, tables, and experimental setups from the full PDFs will allow the system to ground conflict explanations in verifiable citations rather than relying solely on abstract summaries.

**AI Tool Disclosure:** Gemini was used to structure the repository layout, draft the Python experiment runner (`src/run_experiments.py`), and refine the Markdown report formatting. All paper selections, gold-label annotations, and manual evaluation scores were verified independently.
