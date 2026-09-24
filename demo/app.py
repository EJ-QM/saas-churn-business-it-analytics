"""
SaaS Churn — Business & IT Analytics demo.

Two tabs on the same underlying model and predictions:
  - IT / Product view: churn drivers tied to service configuration
  - Business / Finance view: revenue at risk among flagged customers

Run with: streamlit run app.py   (from the demo/ directory)
"""
import os
import joblib
import pandas as pd
import streamlit as st
import plotly.express as px

ARTIFACTS_DIR = os.path.join(os.path.dirname(__file__), "artifacts")

st.set_page_config(page_title="Churn Analytics — IT & Business View", layout="wide")


@st.cache_resource
def load_artifacts():
    model = joblib.load(os.path.join(ARTIFACTS_DIR, "xgb_model.joblib"))
    feature_columns = joblib.load(os.path.join(ARTIFACTS_DIR, "feature_columns.joblib"))
    df = pd.read_csv(os.path.join(ARTIFACTS_DIR, "cleaned_data.csv"))
    return model, feature_columns, df


def build_features(df, feature_columns):
    model_df = df.drop(columns=["customerID", "TotalCharges"]).copy()
    model_df["Churn"] = (model_df["Churn"] == "Yes").astype(int)
    X = pd.get_dummies(model_df.drop(columns=["Churn"]), drop_first=True)
    # Align columns to the exact training-time order/set
    X = X.reindex(columns=feature_columns, fill_value=0)
    return X, model_df["Churn"]


model, feature_columns, df = load_artifacts()
X, y_true = build_features(df, feature_columns)
proba = model.predict_proba(X)[:, 1]

results = df.copy()
results["churn_probability"] = proba

st.title("Customer Churn — Business & IT Analytics")
st.caption(
    "One model, two audiences: an IT/Product view of service-configuration churn drivers, "
    "and a Business/Finance view of revenue at risk. Built on the IBM/Kaggle Telco Customer "
    "Churn dataset (7,043 customers)."
)

threshold = st.sidebar.slider(
    "High-risk probability threshold", min_value=0.05, max_value=0.95, value=0.5, step=0.05,
    help="Lower = flags more customers (higher recall, lower precision). See the research log "
         "for the honest precision/recall trade-off behind this choice.",
)
results["flagged_high_risk"] = results["churn_probability"] >= threshold

tab_it, tab_business = st.tabs(["🖥️ IT / Product view", "💰 Business / Finance view"])

with tab_it:
    st.subheader("Churn drivers tied to service configuration")
    importances = pd.Series(model.feature_importances_, index=feature_columns).sort_values(ascending=False).head(10)
    fig = px.bar(
        importances.sort_values(),
        orientation="h",
        labels={"value": "Feature importance", "index": ""},
        title="Top 10 model features",
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Churn rate by contract type")
    contract_churn = df.groupby("Contract")["Churn"].apply(lambda s: (s == "Yes").mean())
    st.bar_chart(contract_churn)

    st.subheader("Flagged customers by internet service type")
    flagged_by_service = results[results["flagged_high_risk"]]["InternetService"].value_counts()
    st.bar_chart(flagged_by_service)

with tab_business:
    st.subheader("Revenue at risk")
    total_mrr = df["MonthlyCharges"].sum()
    flagged_mrr = results.loc[results["flagged_high_risk"], "MonthlyCharges"].sum()

    col1, col2, col3 = st.columns(3)
    col1.metric("Total monthly recurring revenue", f"${total_mrr:,.0f}")
    col2.metric("Customers flagged high-risk", f"{results['flagged_high_risk'].sum():,} "
                f"({results['flagged_high_risk'].mean():.1%})")
    col3.metric("MRR behind flagged customers", f"${flagged_mrr:,.0f}",
                f"{flagged_mrr / total_mrr:.1%} of total MRR")

    st.subheader("Highest-risk customers by revenue")
    top_risk = results[results["flagged_high_risk"]].sort_values(
        "MonthlyCharges", ascending=False
    )[["customerID", "Contract", "tenure", "MonthlyCharges", "churn_probability"]].head(20)
    st.dataframe(top_risk, use_container_width=True)

    st.caption(
        "Note: 'flagged as high-risk' is not the same as 'will definitely churn' — see the "
        "research log's honest precision/recall discussion and the false-positive case study "
        "before treating this list as a guaranteed loss."
    )

st.divider()
st.caption(
    "Model: XGBoost, tuned for higher recall on churners (see notebooks/churn_research_log.ipynb "
    "for the full research log, baseline comparison, and case studies including a root-caused "
    "failure)."
)
