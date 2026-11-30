# Overview
Tata Play Subscriber Retention & Support Copilot — starter implementation, not a completed submission. All data is fictional.

# Reproduce
1. Create a Python 3.11 virtual environment and activate it.
2. `pip install -r requirements.txt`
3. Copy the supplied `generate_data.py` and `mock_llm.py` verbatim from the assignment (pages 4–28). They are not included as standalone files because PDF line wrapping prevents guaranteeing an unmodified transcription.
4. `python generate_data.py`
5. `python part_a.py`

# Part A
The script audits missing values and duplicates, standardizes cities and auto-renew, removes invalid ages and orphan recharges, reconstructs malformed amounts, and creates SQLite tables. Missing subscriber values are not imputed to avoid leakage. Run the script to obtain actual results; no results have been verified yet.

# Part B
Pending: train/validation/test split, leakage experiment, preprocessing, grid searches, cost threshold selection and persistence. Shared feature construction is included in features.py. Exclude closure_request_logged and next_cycle_recharge_inr from predictors because they are known after the observation window.

# Part C
Pending: clustering, spend regression and revenue-at-risk ranking.

# Part D
A starter offline chat client and chunking function are included. Classification, extraction, embedding retrieval and retention briefs remain to be implemented and evaluated.

# Limitations and Next Steps
Synthetic data, single observation window, deterministic mock model, retrospective priority list. Complete and verify all pending tasks before submitting. This archive is not a public GitHub repository.
