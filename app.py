
import streamlit as st
import pandas as pd
import os

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="BharatTrip | AI Refund Operations",
    page_icon="✈️",
    layout="wide"
)

st.title("BharatTrip | AI Refund Operations Monitor")
st.caption(
    "AI-assisted refund reconciliation, exception monitoring "
    "and escalation management"
)

DATA_FOLDER = "bharattrip_dashboard_data"


# --------------------------------------------------
# DATA LOADING
# --------------------------------------------------

@st.cache_data
def load_data(filename):
    path = os.path.join(DATA_FOLDER, filename)

    if os.path.exists(path):
        return pd.read_csv(path)

    return pd.DataFrame()


support = load_data("prototype_support.csv")
finance = load_data("prototype_finance.csv")
reconciliation = load_data("reconciliation_summary.csv")
exceptions = load_data("exception_details.csv")
exception_summary = load_data("exception_summary.csv")

escalations = load_data("escalation_monitor.csv")
case_reviews = load_data("case_review_report.csv")
ai_summary = load_data("ai_category_summary.csv")

support_only = load_data("support_only_report.csv")
finance_only = load_data("finance_only_report.csv")
unmatched_escalations = load_data("unmatched_escalations.csv")
revised_references = load_data("revised_reference_report.csv")


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("Navigation")

section = st.sidebar.radio(
    "Select Dashboard Section",
    [
        "Overview",
        "Reconciliation",
        "Exception Monitoring",
        "Escalation Tracking",
        "AI-Assisted Case Review"
    ]
)

st.sidebar.divider()
st.sidebar.info(
    "Prototype for refund operations decision support. "
    "All financial decisions require human verification."
)


# --------------------------------------------------
# OVERVIEW
# --------------------------------------------------

if section == "Overview":

    st.header("Operations Overview")

    total_support = len(support)
    total_finance = len(finance)
    total_escalations = len(escalations)
    open_escalations = (
        len(escalations[
            escalations["Escalation_Status"].astype(str).str.lower() == "open"
        ])
        if "Escalation_Status" in escalations.columns else 0
    )

    total_exceptions = len(exceptions)
    ai_cases = len(case_reviews)

    c1, c2, c3 = st.columns(3)

    c1.metric("Support Records", f"{total_support:,}")
    c2.metric("Finance Records", f"{total_finance:,}")
    c3.metric("Total Escalations", f"{total_escalations:,}")

    c4, c5, c6 = st.columns(3)

    c4.metric("Open Escalations", f"{open_escalations:,}")
    c5.metric("Exception Records", f"{total_exceptions:,}")
    c6.metric("AI-Reviewed Cases", f"{ai_cases:,}")

    st.divider()

    st.subheader("Exception Category Summary")

    if not exception_summary.empty:
        st.dataframe(exception_summary, use_container_width=True)

    st.subheader("Escalation Priority Distribution")

    if "Priority" in escalations.columns:
        priority_data = (
            escalations["Priority"]
            .value_counts()
            .rename_axis("Priority")
            .reset_index(name="Cases")
        )

        st.bar_chart(
            priority_data.set_index("Priority")
        )


# --------------------------------------------------
# RECONCILIATION
# --------------------------------------------------

elif section == "Reconciliation":

    st.header("Support-Finance Reconciliation")

    st.write(
        "Review refund references that appear in Support and Finance "
        "records, along with unmatched records."
    )

    if not reconciliation.empty:
        st.subheader("Reconciliation Summary")
        st.dataframe(reconciliation, use_container_width=True)

    tabs = st.tabs([
        "Support Only",
        "Finance Only",
        "Unmatched Escalations",
        "Revised References"
    ])

    with tabs[0]:
        st.dataframe(support_only, use_container_width=True)

    with tabs[1]:
        st.dataframe(finance_only, use_container_width=True)

    with tabs[2]:
        st.dataframe(unmatched_escalations, use_container_width=True)

    with tabs[3]:
        st.dataframe(revised_references, use_container_width=True)


# --------------------------------------------------
# EXCEPTION MONITORING
# --------------------------------------------------

elif section == "Exception Monitoring":

    st.header("Automated Exception Monitoring")

    if not exceptions.empty:

        exception_types = sorted(
            exceptions["Exception_Type"]
            .dropna()
            .astype(str)
            .unique()
        )

        selected_types = st.multiselect(
            "Filter by Exception Type",
            exception_types,
            default=exception_types
        )

        filtered = exceptions[
            exceptions["Exception_Type"].astype(str).isin(selected_types)
        ]

        st.metric("Filtered Exception Records", len(filtered))

        st.dataframe(filtered, use_container_width=True)

        st.download_button(
            "Download Exception Report",
            filtered.to_csv(index=False).encode("utf-8"),
            file_name="BharatTrip_Exception_Report.csv",
            mime="text/csv"
        )

    if not exception_summary.empty:
        st.subheader("Exception Summary")
        st.dataframe(exception_summary, use_container_width=True)


# --------------------------------------------------
# ESCALATION TRACKING
# --------------------------------------------------

elif section == "Escalation Tracking":

    st.header("Escalation Monitoring")

    if not escalations.empty:

        statuses = sorted(
            escalations["Escalation_Status"]
            .dropna()
            .astype(str)
            .unique()
        )

        priorities = sorted(
            escalations["Priority"]
            .dropna()
            .astype(str)
            .unique()
        )

        selected_status = st.multiselect(
            "Filter by Status",
            statuses,
            default=statuses
        )

        selected_priority = st.multiselect(
            "Filter by Priority",
            priorities,
            default=priorities
        )

        filtered = escalations[
            escalations["Escalation_Status"].astype(str).isin(selected_status)
            & escalations["Priority"].astype(str).isin(selected_priority)
        ]

        st.metric("Filtered Escalations", len(filtered))

        st.dataframe(filtered, use_container_width=True)

        st.download_button(
            "Download Escalation Report",
            filtered.to_csv(index=False).encode("utf-8"),
            file_name="BharatTrip_Escalation_Report.csv",
            mime="text/csv"
        )


# --------------------------------------------------
# AI-ASSISTED CASE REVIEW
# --------------------------------------------------

elif section == "AI-Assisted Case Review":

    st.header("AI-Assisted Case Review")

    st.info(
        "This prototype uses transparent, rule-based complaint "
        "classification. Recommendations are decision support "
        "and must be reviewed by the responsible team."
    )

    if not ai_summary.empty:
        st.subheader("Issue Category Summary")
        st.dataframe(ai_summary, use_container_width=True)

    if not case_reviews.empty:

        categories = sorted(
            case_reviews["AI_Issue_Category"]
            .dropna()
            .astype(str)
            .unique()
        )

        selected_categories = st.multiselect(
            "Filter by AI Issue Category",
            categories,
            default=categories
        )

        filtered = case_reviews[
            case_reviews["AI_Issue_Category"]
            .astype(str)
            .isin(selected_categories)
        ]

        st.metric("Cases Reviewed", len(filtered))

        st.dataframe(filtered, use_container_width=True)

        st.download_button(
            "Download AI Case Review Report",
            filtered.to_csv(index=False).encode("utf-8"),
            file_name="BharatTrip_AI_Case_Review.csv",
            mime="text/csv"
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "BharatTrip AI Refund Operations Prototype | "
    "Internal assessment demonstration | "
    "No live payment or external system integrations"
)
