
import streamlit as st
import pandas as pd
import plotly.express as px
import os

# Page configuration
st.set_page_config(
    page_title="ADAS Highway Overtaking System",
    page_icon="🚗",
    layout="wide"
)

# Dataset paths
BASE_PATH = "PS 16 - ADAS Highway Overtaking/Dataset/"

# Load datasets
@st.cache_data
def load_data():

    files = {
        "scenarios": "highway_scenarios.csv",
        "detection": "detection_results.csv",
        "risk": "risk_estimation_results.csv",
        "warnings": "driver_warning_results.csv",
        "reliability": "occlusion_failure_results.csv",
        "decisions": "overtaking_decisions.csv"
    }

    data = {}

    for key, filename in files.items():
        path = os.path.join(BASE_PATH, filename)

        if not os.path.exists(path):
            raise FileNotFoundError(
                f"Dataset not found: {path}"
            )

        data[key] = pd.read_csv(path)

    return data


try:
    data = load_data()

    scenarios = data["scenarios"]
    detection = data["detection"]
    risk = data["risk"]
    warnings = data["warnings"]
    reliability = data["reliability"]
    decisions = data["decisions"]

    # Dashboard heading
    st.title("🚗 ADAS Highway Overtaking Safety Dashboard")

    st.caption(
        "AI-Based Decision Support for Safe Highway Overtaking "
        "Under Restricted Visibility"
    )

    st.info(
        "This dashboard presents results from a simulated "
        "ADAS highway overtaking environment."
    )

    # Sidebar
    st.sidebar.title("Dashboard Navigation")

    section = st.sidebar.radio(
        "Select Section",
        [
            "Overview",
            "Collision Risk Analysis",
            "Sensor Performance",
            "Overtaking Decisions",
            "Driver Warnings",
            "Scenario Explorer"
        ]
    )

    # Overview
    if section == "Overview":

        st.header("System Overview")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Scenarios", len(scenarios))

        col2.metric(
            "Critical Risk Cases",
            int((risk["Collision_Risk"] == "CRITICAL").sum())
        )

        col3.metric(
            "Abort Decisions",
            int(
                (decisions["Overtaking_Decision"]
                 == "ABORT / DO NOT OVERTAKE").sum()
            )
        )

        col4.metric(
            "Conditional Overtaking",
            int(
                (decisions["Overtaking_Decision"]
                 == "OVERTAKE CONDITIONALLY").sum()
            )
        )

        st.subheader("Visibility Conditions")

        fig = px.pie(
            scenarios,
            names="Visibility",
            title="Highway Visibility Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("System Workflow")

        st.markdown("""
        1. **Scenario Simulation** – Generates highway conditions.
        2. **Vehicle Detection** – Simulates camera and radar detection.
        3. **Risk Estimation** – Evaluates collision risk.
        4. **Driver Warning** – Generates safety alerts.
        5. **Reliability Analysis** – Evaluates occlusion and sensor failures.
        6. **Overtaking Decision** – Recommends a safe simulated action.
        """)

    # Collision Risk Analysis
    elif section == "Collision Risk Analysis":

        st.header("Collision Risk Analysis")

        risk_counts = risk["Collision_Risk"].value_counts().reset_index()
        risk_counts.columns = ["Risk Level", "Scenario Count"]

        fig = px.bar(
            risk_counts,
            x="Risk Level",
            y="Scenario Count",
            color="Risk Level",
            title="Collision Risk Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Risk Estimation Results")

        st.dataframe(risk, use_container_width=True)

    # Sensor Performance
    elif section == "Sensor Performance":

        st.header("Sensor Detection Performance")

        detection_counts = (
            detection["Detection_Status"]
            .value_counts()
            .reset_index()
        )

        detection_counts.columns = [
            "Detection Status",
            "Count"
        ]

        fig = px.bar(
            detection_counts,
            x="Detection Status",
            y="Count",
            title="Reliable vs Uncertain Detection"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Sensor Reliability Under Failure")

        reliability_counts = (
            reliability["System_Reliability"]
            .value_counts()
            .reset_index()
        )

        reliability_counts.columns = [
            "System Reliability",
            "Count"
        ]

        fig2 = px.pie(
            reliability_counts,
            names="System Reliability",
            values="Count",
            title="System Reliability Distribution"
        )

        st.plotly_chart(fig2, use_container_width=True)

    # Overtaking Decisions
    elif section == "Overtaking Decisions":

        st.header("AI-Based Overtaking Decisions")

        decision_counts = (
            decisions["Overtaking_Decision"]
            .value_counts()
            .reset_index()
        )

        decision_counts.columns = [
            "Decision",
            "Count"
        ]

        fig = px.bar(
            decision_counts,
            x="Decision",
            y="Count",
            title="Overtaking Decision Distribution",
            color="Decision"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Decision Records")

        st.dataframe(
            decisions[
                [
                    "Scenario_ID",
                    "Collision_Risk",
                    "Visibility",
                    "Traffic_Density",
                    "System_Reliability",
                    "Overtaking_Decision",
                    "Decision_Explanation"
                ]
            ],
            use_container_width=True
        )

    # Driver Warnings
    elif section == "Driver Warnings":

        st.header("Driver Warning Analysis")

        warning_column = "Driver_Warning"

        if warning_column in warnings.columns:

            warning_counts = (
                warnings[warning_column]
                .value_counts()
                .reset_index()
            )

            warning_counts.columns = ["Warning", "Count"]

            fig = px.bar(
                warning_counts,
                x="Warning",
                y="Count",
                title="Driver Warning Distribution"
            )

            st.plotly_chart(fig, use_container_width=True)

        else:
            st.warning(
                "Driver warning column name differs from "
                "the expected name. Available columns:"
            )
            st.write(warnings.columns.tolist())

        st.subheader("Driver Warning Records")

        st.dataframe(warnings, use_container_width=True)

    # Scenario Explorer
    elif section == "Scenario Explorer":

        st.header("Highway Scenario Explorer")

        scenario_ids = scenarios["Scenario_ID"].tolist()

        selected_id = st.selectbox(
            "Select Scenario ID",
            scenario_ids
        )

        selected_scenario = scenarios[
            scenarios["Scenario_ID"] == selected_id
        ]

        st.subheader("Selected Scenario Details")

        st.dataframe(
            selected_scenario,
            use_container_width=True
        )

        selected_decision = decisions[
            decisions["Scenario_ID"] == selected_id
        ]

        if not selected_decision.empty:

            st.subheader("Overtaking Decision")

            st.write(
                selected_decision[
                    [
                        "Overtaking_Decision",
                        "Decision_Explanation"
                    ]
                ].iloc[0]
            )

    st.sidebar.success("Dashboard Loaded Successfully")

except Exception as e:

    st.error(f"Dashboard Error: {e}")

    st.info(
        "Check that all six CSV datasets exist in the Dataset folder."
    )
