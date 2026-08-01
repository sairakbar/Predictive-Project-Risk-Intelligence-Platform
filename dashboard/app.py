import streamlit as st
import pandas as pd
import os


# Page configuration
st.set_page_config(
    page_title="Construction Risk Intelligence Platform",
    layout="wide"
)


# Title
st.title("🏗️ Predictive Project Risk Intelligence Platform")

st.write(
    """
    Machine learning platform predicting construction
    project delays and cost overruns.
    """
)


# Load data
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "project_risk_scores.csv"
)


df = pd.read_csv(DATA_PATH)
st.write(df.columns)


# KPI section
col1, col2, col3, col4 = st.columns(4)


with col1:
    st.metric(
        "Total Projects",
        len(df)
    )


with col2:
    st.metric(
        "Average Risk Score",
        round(df["RiskScore"].mean(), 2)
    )


with col3:
    high_risk = len(
        df[
            df["RiskCategory"].isin(
                ["High", "Critical"]
            )
        ]
    )

    st.metric(
        "High Risk Projects",
        high_risk
    )


with col4:
    st.metric(
        "Average Budget",
        f"£{round(df['Budget'].mean(),0):,.0f}"
    )


# Risk distribution

st.subheader("Risk Category Distribution")

risk_counts = (
    df["RiskCategory"]
    .value_counts()
)


st.bar_chart(
    risk_counts
)


# Show projects
# Filters

st.sidebar.header("Risk Filters")


selected_region = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)


selected_category = st.sidebar.multiselect(
    "Select Risk Category",
    options=df["RiskCategory"].unique(),
    default=df["RiskCategory"].unique()
)


filtered_df = df[
    (df["Region"].isin(selected_region))
    &
    (df["RiskCategory"].isin(selected_category))
]
# Regional Risk Analysis

st.subheader("Risk by Region")


region_risk = (
    filtered_df
    .groupby("Region")["RiskScore"]
    .mean()
    .sort_values(ascending=False)
)


st.bar_chart(
    region_risk
)
# Contractor Risk Analysis

st.subheader("Contractor Risk Profile")


contractor_risk = (
    filtered_df
    .groupby("Contractor")["RiskScore"]
    .mean()
    .sort_values(ascending=False)
)


st.bar_chart(
    contractor_risk
)
# Risk Drivers

st.subheader("Key Project Risk Drivers")


risk_drivers = pd.DataFrame(
    {
        "Risk Factor": [
            "Contractor Risk",
            "Supplier Risk",
            "Client Risk",
            "Complexity Score",
            "Inflation Impact"
        ],

        "Average Score": [
            filtered_df["ContractorRisk"].mean(),
            filtered_df["SupplierRisk"].mean(),
            filtered_df["ClientRisk"].mean(),
            filtered_df["ComplexityScore"].mean(),
            filtered_df["InflationImpact"].mean()
        ]
    }
)


risk_drivers = (
    risk_drivers
    .set_index("Risk Factor")
    .sort_values(
        "Average Score",
        ascending=False
    )
)


st.bar_chart(
    risk_drivers
)
# Individual Project Explorer

st.subheader("🔎 Project Risk Explorer")


selected_project = st.selectbox(
    "Select Project",
    options=filtered_df["ProjectID"].unique()
)


project_data = filtered_df[
    filtered_df["ProjectID"] == selected_project
].iloc[0]


col1, col2, col3, col4 = st.columns(4)


with col1:
    st.metric(
        "Risk Score",
        round(project_data["RiskScore"], 2)
    )


with col2:
    st.metric(
        "Risk Category",
        project_data["RiskCategory"]
    )


with col3:
    st.metric(
        "Delay Probability",
        f"{round(project_data['DelayProbability'], 2)}%"
    )


with col4:
    st.metric(
        "Cost Overrun Probability",
        f"{round(project_data['CostOverrunProbability'], 2)}%"
    )

# Budget vs Risk Analysis

st.subheader("Budget vs Project Risk")


st.scatter_chart(
    filtered_df,
    x="Budget",
    y="RiskScore"
)

# Delay vs Cost Risk Analysis

st.subheader("Delay Risk vs Cost Overrun Risk")


st.scatter_chart(
    filtered_df,
    x="DelayProbability",
    y="CostOverrunProbability"
)

st.subheader("Project Risk Overview")


st.dataframe(
   filtered_df[
    [
        "ProjectID",
        "ProjectType",
        "Region",
        "RiskScore",
        "RiskCategory",
        "DelayProbability",
        "CostOverrunProbability"
    ]
]
)