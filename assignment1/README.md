# Detecting Scientific Conflicts with Prompting (Assignment 1)

**Course:** Engineering with Generative AI (Winter Semester 2026/27) — RPTU  
**Author:** Evneet Kour  

This repository contains the gold-label dataset, prompting code, model outputs, and report for **Assignment 1**, designed to extend into **Assignment 2 (RAG)** and **Assignment 3 (Agentic AI)** using the same three paper pairs.

## Repository Structure

```text
.
├── README.md
├── requirements.txt
├── .env.example
├── data/
│   ├── gold/
│   │   ├── pair_1_gold.json       # Gold reference for Time Series Forecasting (Elsayed 2021 vs. Zeng 2023)
│   │   ├── pair_2_gold.json       # Gold reference for Attention Explainability (Jain 2019 vs. Wiegreffe 2019)
│   │   └── pair_3_gold.json       # Gold reference for LLM Emergent Abilities (Wei 2022 vs. Schaeffer 2023)
│   └── inputs/
│       └── paper_pairs.json       # Standardized paper texts/abstracts fed across prompting strategies
├── src/
│   ├── prompts.py                 # Zero-shot and Structured Few-Shot prompting templates
│   ├── run_experiments.py         # Runs both prompting strategies across all 3 pairs and exports JSON
│   └── evaluate.py                # Compares predicted conflict types against gold labels
├── outputs/
│   └── model_predictions.json     # Reproducible JSON outputs from all experiments
└── report/
    └── assignment1_report.md      # 2-page assignment report source
```

## Setup & Reproduction

1. **Install dependencies:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Configure API credentials:**
   ```bash
   cp .env.example .env
   # Add your GEMINI_API_KEY inside .env
   ```

3. **Run prompting experiments:**
   ```bash
   python src/run_experiments.py
   ```
   This reads `data/inputs/paper_pairs.json`, runs both `zero_shot` and `structured_few_shot` prompts, and writes structured JSON outputs to `outputs/model_predictions.json`.

4. **Verify against gold labels:**
   ```bash
   python src/evaluate.py
   ```
