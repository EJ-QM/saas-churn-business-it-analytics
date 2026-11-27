# SaaS Churn — Business & IT Analytics

A two-audience analytics project on the IBM/Kaggle Telco Customer Churn dataset:
one underlying model and dataset, viewed through **two lenses** — an IT/Product
lens (service usage, tech support, contract/infrastructure signals) and a
Business/Finance lens (revenue at risk, monthly/total charges, retention ROI).

> Status: ✅ Core pipeline complete (background research → EDA → baseline → improved
> model → evaluation → case studies → demo). See "Results" below for the real,
> honestly-reported numbers.

## Why this project

Built for internship applications where a single project needs to speak to two
different reviewer audiences without being two separate, thinner projects:

- **IT / Business-Systems-Analyst reviewers** care about service architecture
  signals — internet service type, tech support, streaming add-ons, contract
  structure — as churn drivers and as levers a product/ops team can pull.
- **Business/Finance reviewers** care about churn as **revenue lost**, and want
  to see monthly/total charges translated into dollar-impact framing, not just
  classification accuracy.

The Telco Customer Churn dataset genuinely has both kinds of columns in the
same rows, so this is one honest project, not a business project wearing an IT
label.

## Target roles this project supports
- WeChain — Data Analyst, Fintech
- Data & Analytics Intern, Singapore-based fintech/payments scale-up
- Product Data Analyst, Singapore-based global AI product company (ICT /
  Business-Systems-Analyst classification)

## Dataset
- **Source:** IBM/Kaggle Telco Customer Churn dataset (`WA_Fn-UseC_-Telco-Customer-Churn.csv`)
- **Size:** 7,043 customers × 21 columns
- **Target:** `Churn` (Yes/No)
- Mix of IT/technical columns (`InternetService`, `TechSupport`, `StreamingTV`,
  `StreamingMovies`, `Contract`, `MultipleLines`) and business/finance columns
  (`MonthlyCharges`, `TotalCharges`, `tenure`)

## Project log (research-log structure)

This project is built and documented as a real research log, in this order.
Full detail, real executed code, and figures are in
`notebooks/churn_research_log.ipynb`.

- [x] **1. Background research** — churn modeling fundamentals, why this
      dataset is a standard benchmark, and pitfalls checked for explicitly:
      class imbalance, `TotalCharges`/`tenure` leakage risk, blank-string
      missingness
- [x] **2. Data exploration** — confirmed 11 rows with unparseable
      `TotalCharges` (all `tenure=0`, dropped), confirmed 26.6% churn rate,
      confirmed `TotalCharges` ≈ `tenure × MonthlyCharges` (corr 0.9996) →
      dropped `TotalCharges` from features to avoid redundant/leaky signal
- [x] **3. Baseline model** — logistic regression, scored honestly *before*
      anything fancier (see Results)
- [x] **4. Improved model** — XGBoost with `scale_pos_weight` for class
      imbalance — **not a uniform win**; it trades precision for recall
      rather than beating the baseline outright (see Results)
- [x] **5. Evaluation** — feature importance (IT lens) + revenue-at-risk
      (Business lens); includes one visible correction where an earlier
      written claim didn't match the actual printed output
- [x] **6. Annotated reasoning / case studies** — 4 real customers (true
      positive, true negative, false positive, false negative), with the
      false negative fully root-caused
- [x] **7. Demo** — two-tab Streamlit dashboard (IT view / Business view) in
      `demo/app.py`, running against the actual saved trained model
- [x] **8. Final README** — this section, with real numbers below

## Repo structure
```
saas-churn-business-it-analytics/
├── README.md
├── .env                  # not committed — see .gitignore
├── .gitignore
├── data/                 # raw + processed dataset
├── notebooks/            # the research-log notebook(s)
├── src/                  # reusable functions pulled out of the notebook
├── reports/              # exported figures / case-study writeups
└── demo/                 # Streamlit two-view dashboard
```

## Results

All numbers below are real, executed outputs from `notebooks/churn_research_log.ipynb`
(75/25 stratified train/test split, `random_state=42`), not projections.

| Metric | Baseline (Logistic Regression) | Improved (XGBoost) |
|---|---|---|
| Accuracy | 0.8066 | 0.7435 |
| Precision | 0.6553 | 0.5111 |
| Recall | 0.5739 | 0.7859 |
| F1 | 0.6119 | 0.6194 |
| ROC-AUC | 0.8383 | 0.8343 |
| PR-AUC | 0.6215 | 0.6441 |

**Honest headline:** XGBoost does not beat the baseline on accuracy, precision, or ROC-AUC —
they're essentially tied on ROC-AUC. What it does is trade precision for a large recall gain
(+0.21), which is a deliberate, defensible choice *for this use case specifically* (missing an
actual churner typically costs more than an unnecessary retention offer), not a clean win across
every metric. Full reasoning is in Section 4 of the notebook.

**IT / Product lens — top churn drivers:** `Contract` type (two-year and one-year vs.
month-to-month) and `InternetService` (fiber vs. none) dominate feature importance. `tenure`
ranks 9th, not top-3 — an earlier draft of this notebook claimed otherwise and the notebook
contains a visible correction rather than a silent edit.

**Business / Finance lens — revenue at risk (test set, 1,758 customers):**
- Total monthly recurring revenue: $113,319.20
- Flagged high-risk: 718 customers (40.8%), carrying $54,048.60/month (47.7% of test MRR)
- Correctly-flagged (true positive) MRR: $27,869.30/month

## Case studies
Four real customers from the test set are walked through in Section 6 of the notebook: a
confidently-correct true positive, a confidently-correct true negative, a false positive (the
real cost of the recall-favoring model choice), and a false negative that is fully root-caused —
the model's two strongest "safe" signals (long contract, no internet service) both pointed the
wrong way for one specific early-tenure customer who churned anyway.

## Honest limitations
- Single dataset snapshot, not a live production feed — no temporal drift/monitoring story,
  which a real IT/Ops deployment would need
- `TotalCharges` was dropped from the model features (not the dataset) after confirming it's
  ≈`tenure × MonthlyCharges` (corr 0.9996) — a documented decision, not a silent one
- The higher-recall model systematically under-flags early churn among customers who otherwise
  look low-risk on contract type and service tier (see the root-caused false negative case) —
  a real blind spot, not a hypothetical one
- "Flagged as high-risk" is not "will definitely churn" — the demo explicitly caveats this next
  to the revenue-at-risk numbers

## Running the demo
```
cd demo
pip install -r requirements.txt
streamlit run app.py
```
