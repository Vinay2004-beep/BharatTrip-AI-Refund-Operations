import re
from datetime import date
import pandas as pd
import streamlit as st

st.set_page_config(page_title="BharatTrip Refund Control", layout="wide")
st.title("BharatTrip | Refund Reconciliation & Escalation Triage")
st.caption("AI-assisted operations prototype: deterministic reconciliation first, human/AI review for ambiguous cases.")

uploaded = st.file_uploader("Upload the BharatTrip refund workbook (.xlsx)", type=["xlsx"])
SNAPSHOT = pd.Timestamp("2026-06-30")

def normalize_id(value):
    if pd.isna(value):
        return None
    match = re.search(r"RF[\s-]*(\d+)", str(value).upper())
    return f"RF-{match.group(1)}" if match else str(value).strip().upper()

def parse_dates(series):
    return pd.to_datetime(series, errors="coerce", dayfirst=True, format="mixed")

def clean_status(series):
    return series.fillna("").astype(str).str.strip().str.lower()

def complaint_bucket(text):
    t = str(text).lower()
    if any(x in t for x in ["no response", "no reply", "status update", "follow-ups", "no update"]):
        return "Communication / no update"
    if any(x in t for x in ["no record", "never received", "ignored", "no ticket", "reference number"]):
        return "Intake / tracker gap"
    if any(x in t for x in ["different refund figures", "less than", "short payment", "deduction"]):
        return "Amount / deduction dispute"
    if any(x in t for x in ["marked complete", "not credited", "unpaid", "approval queue", "payout stuck"]):
        return "Payment / status mismatch"
    if any(x in t for x in ["rejected", "decline"]):
        return "Decline explanation"
    return "Needs human classification"

def build_outputs(xlsx):
    support = pd.read_excel(xlsx, sheet_name="Support_Tracker")
    finance = pd.read_excel(xlsx, sheet_name="Finance_Tracker")
    escalations = pd.read_excel(xlsx, sheet_name="Escalations")

    support["Normalized ID"] = support["Ticket ID"].map(normalize_id)
    finance["Normalized ID"] = finance["Ref No"].map(normalize_id)
    escalations["Normalized ID"] = escalations["Related Ticket / Ref"].map(normalize_id)

    support["Request Date Parsed"] = parse_dates(support["Request Date"])
    finance["Received On Parsed"] = parse_dates(finance["Received On"])
    finance["Processed On Parsed"] = parse_dates(finance["Processed On"])

    # Preserve duplicate-ID groups as explicit exceptions; do not silently overwrite them.
    s_dupes = support[support["Normalized ID"].duplicated(keep=False)].copy()
    f_dupes = finance[finance["Normalized ID"].duplicated(keep=False)].copy()

    s_one = support.drop_duplicates("Normalized ID", keep="first")
    f_one = finance.drop_duplicates("Normalized ID", keep="first")

    left = s_one[["Normalized ID", "Ticket ID", "Agent", "Route", "Refund Amount (INR)", "Status", "Request Date Parsed"]]
    right = f_one[["Normalized ID", "Ref No", "Agent Name", "Sector", "Amount Paid (INR)", "Deduction (INR)", "Payout Status", "Received On Parsed", "Processed On Parsed"]]
    merged = left.merge(right, on="Normalized ID", how="outer", indicator=True)

    s_status = clean_status(merged["Status"])
    f_status = clean_status(merged["Payout Status"])
    reasons = []

    for _, row in merged.iterrows():
        flags = []
        rid = row["Normalized ID"]
        if rid in set(s_dupes["Normalized ID"].dropna()):
            flags.append("Duplicate Support ID - manual review")
        if rid in set(f_dupes["Normalized ID"].dropna()):
            flags.append("Duplicate Finance ID - manual review")
        if row["_merge"] == "left_only":
            flags.append("Support record missing in Finance")
        elif row["_merge"] == "right_only":
            flags.append("Finance record missing in Support")
        else:
            ss = str(row["Status"]).strip().lower()
            fs = str(row["Payout Status"]).strip().lower()
            if ss == "closed" and fs in ["pending payout", "declined"]:
                flags.append("Support closed before Finance completion")
            if fs == "pending payout":
                received = row["Received On Parsed"]
                age = (SNAPSHOT - received).days if pd.notna(received) else None
                if age is not None and age > 7:
                    flags.append(f"Pending payout older than 7 days ({age} days)")
            if fs == "refund done":
                paid = row["Amount Paid (INR)"]
                deduction = row["Deduction (INR)"]
                requested = row["Refund Amount (INR)"]
                if pd.notna(paid) and pd.notna(requested):
                    if pd.notna(deduction):
                        if abs((paid + deduction) - requested) > 1:
                            flags.append("Paid + deduction does not reconcile to requested amount")
                    elif paid < requested:
                        flags.append("Paid below requested amount; deduction is blank")
        reasons.append("; ".join(flags) if flags else "No rule-based exception detected")

    merged["Exception Flags"] = reasons
    merged["Review Required"] = merged["Exception Flags"].ne("No rule-based exception detected")

    escalations["Complaint Category (rule-based)"] = escalations["Complaint"].map(complaint_bucket)
    escalations["Raised On Parsed"] = parse_dates(escalations["Raised On"])
    escalations["Open Age"] = pd.to_numeric(escalations["Days Open"], errors="coerce")

    return support, finance, escalations, merged, s_dupes, f_dupes

if uploaded:
    support, finance, escalations, merged, s_dupes, f_dupes = build_outputs(uploaded)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Support rows", f"{len(support):,}")
    c2.metric("Finance rows", f"{len(finance):,}")
    c3.metric("Escalations", f"{len(escalations):,}")
    c4.metric("Open escalations", f"{(clean_status(escalations['Status']) == 'open').sum():,}")

    st.subheader("1. Reconciliation overview")
    counts = merged["_merge"].value_counts()
    st.write({
        "Matched normalized IDs": int(counts.get("both", 0)),
        "Support only": int(counts.get("left_only", 0)),
        "Finance only": int(counts.get("right_only", 0)),
        "Support duplicate-ID rows": int(len(s_dupes)),
        "Finance duplicate-ID rows": int(len(f_dupes)),
    })

    st.subheader("2. Exceptions requiring human review")
    exceptions = merged[merged["Review Required"]].copy()
    st.dataframe(exceptions, use_container_width=True, hide_index=True)
    st.download_button(
        "Download reconciliation exceptions (CSV)",
        exceptions.to_csv(index=False).encode("utf-8"),
        file_name="bharattrip_reconciliation_exceptions.csv",
        mime="text/csv"
    )

    st.subheader("3. Escalation triage")
    st.dataframe(
        escalations[["Escalation ID", "Related Ticket / Ref", "Agent / Team", "Complaint",
                     "Complaint Category (rule-based)", "Status", "Days Open"]],
        use_container_width=True, hide_index=True
    )
    st.download_button(
        "Download categorized escalations (CSV)",
        escalations.to_csv(index=False).encode("utf-8"),
        file_name="bharattrip_categorized_escalations.csv",
        mime="text/csv"
    )

    st.subheader("4. AI investigation prompt")
    sample = exceptions.head(25).fillna("").to_dict(orient="records")
    prompt = (
        "You are assisting a refund operations analyst. Review the structured exception records below. "
        "Do not assume a refund was paid unless Finance status says Refund Done. "
        "Do not infer a valid deduction when the deduction field is blank. "
        "Group the exceptions by operational root cause, identify the highest-risk cases, "
        "suggest the next owner/action, and list facts that need human validation. "
        "Do not invent policy or SLA rules. Return a concise table and a short summary.\n\n"
        f"Records: {sample}"
    )
    st.text_area("Copy this prompt into your approved AI assistant for narrative triage", prompt, height=240)
    st.caption("The reconciliation rules are deterministic. AI is used as a second-pass analyst for grouping, prioritization and drafting; humans retain payout, eligibility and deduction decisions.")
else:
    st.info("Upload the supplied BharatTrip workbook to run the reconciliation.")
