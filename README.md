# SaaS Churn — Business & IT Analytics

A two-audience analytics project on the IBM/Kaggle Telco Customer Churn dataset:
one underlying model and dataset, viewed through **two lenses** — an IT/Product
lens (service usage, tech support, contract/infrastructure signals) and a
Business/Finance lens (revenue at risk, monthly/total charges, retention ROI).

> Status: 🚧 In progress. This README is a skeleton and will be filled in as each
> stage of the project log below is completed. Nothing here should be read as a
> final result yet — see the "Results" section for the honest, current state.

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
Each stage is only marked done once it has real executed output behind it.

- [ ] **1. Background research** — what churn modeling is, common pitfalls
      (class imbalance, leakage via `TotalCharges`/`tenure`), why Telco churn
      is a standard benchmark, prior public approaches on this dataset
- [ ] **2. Data exploration** — schema, missingness, class balance, univariate
      and bivariate views split by the IT lens vs. the Business lens
- [ ] **3. Baseline model** — a simple, honestly-scored baseline (logistic
      regression) built and evaluated *before* anything fancier
- [ ] **4. Improved model** — a stronger model (e.g. gradient boosting) with
      proper handling of class imbalance and categorical encoding
- [ ] **5. Evaluation** — honest metrics (precision/recall/F1/ROC-AUC/PR-AUC,
      not just accuracy given class imbalance), compared against the baseline
- [ ] **6. Annotated reasoning / case studies** — 3–5 real customer cases with
      model reasoning traces, including at least one fully root-caused failure
- [ ] **7. Demo** — two-tab dashboard (IT view / Business view) on the same
      underlying predictions
- [ ] **8. Final README** — this file, filled in with real numbers and honest
      limitations once everything above is done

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

## Honest limitations (to be expanded once the modeling stage is done)
- Single dataset snapshot, not a live production feed — no temporal
  drift/monitoring story, which a real IT/Ops deployment would need
- `TotalCharges` is highly collinear with `tenure` × `MonthlyCharges` and is a
  known soft-leakage risk in this dataset; handling of this will be documented
  explicitly in the modeling notebook, not silently dropped without comment

## Results
_Not yet available — baseline and improved model results will be added here
once Stage 3–5 are complete, with the actual evaluated numbers, not
projections._
