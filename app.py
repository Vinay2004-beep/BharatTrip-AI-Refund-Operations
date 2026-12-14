import html

import os
import io
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# =========================================================
# BHARATTRIP | REFUND INTELLIGENCE & OPERATIONS
# =========================================================

st.set_page_config(
    page_title="BharatTrip | Refund Intelligence",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# BHARATTRIP PROFESSIONAL BRAND THEME
# ============================================================

import plotly.express as px

px.defaults.template = "plotly_white"
px.defaults.color_discrete_sequence = [
    "#3B5288", "#FFB21A", "#6079A8",
    "#E49A16", "#8295B8", "#D6A94F"
]

st.markdown("""
<style>
/* Main workspace */
.stApp {
    background-color: #F4F6FA;
    color: #30343B;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #3B5288;
}
[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}
[data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,0.25);
}

/* Main headings */
h1, h2, h3, h4 {
    color: #263B66 !important;
    font-weight: 700 !important;
}

/* KPI metric cards */
[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E1E6EF;
    border-left: 4px solid #FFB21A;
    border-radius: 12px;
    padding: 18px 20px;
    box-shadow: 0 3px 12px rgba(30,50,80,0.06);
}
[data-testid="stMetricLabel"] {
    color: #596579 !important;
    font-weight: 600 !important;
}
[data-testid="stMetricValue"] {
    color: #263B66 !important;
    font-weight: 750 !important;
}

/* Text and captions */
p, label, [data-testid="stCaptionContainer"] {
    color: #30343B;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    background-color: #FFB21A;
    color: #263B66 !important;
    border: 1px solid #E9A00F;
    border-radius: 8px;
    font-weight: 700;
}
.stButton > button:hover,
.stDownloadButton > button:hover {
    background-color: #F0A400;
    border-color: #D99100;
}

/* Input fields and filters */
[data-baseweb="select"] > div,
[data-baseweb="input"] > div,
[data-baseweb="textarea"] > div {
    background-color: #FFFFFF;
    border-color: #D6DCE7;
    color: #30343B;
}

/* Data tables */
[data-testid="stDataFrame"],
[data-testid="stTable"] {
    background-color: #FFFFFF;
    border: 1px solid #E1E6EF;
    border-radius: 10px;
}

/* Expanders and containers */
[data-testid="stExpander"] {
    background: #FFFFFF;
    border: 1px solid #E1E6EF;
    border-radius: 10px;
}

/* Info messages */
[data-testid="stAlert"] {
    border-radius: 9px;
}

/* Dividers */
hr {
    border-color: #DCE2EC;
}

/* BHARATTRIP BRAND IDENTITY */
[data-testid="stSidebar"] {
    background: #3B5288 !important;
}

.bharattrip-brand {
    padding: 12px 0 24px 0;
    margin-bottom: 22px;
    border-bottom: 1px solid rgba(255,255,255,0.25);
}

.bharattrip-wordmark {
    position: relative;
    display: inline-flex;
    align-items: baseline;
    font-family: Arial, sans-serif;
    font-size: 35px;
    font-weight: 750;
    letter-spacing: -1.8px;
    line-height: 1.3;
}

.bharat-text {
    color: #FFFFFF;
}

.trip-text {
    color: #FFB21A;
}

.bharattrip-dot {
    position: absolute;
    width: 9px;
    height: 9px;
    background: #FFB21A;
    border-radius: 50%;
    top: -3px;
    left: 13px;
}

.bharattrip-subtitle {
    color: #FFFFFF;
    font-size: 9px;
    font-weight: 650;
    letter-spacing: 0.8px;
    margin-top: 5px;
}
\n
/* BHARATTRIP LOGO COLOUR FIX */
[data-testid="stSidebar"] .bharattrip-wordmark .bharat-text {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] .bharattrip-wordmark .trip-text {
    color: #FFB21A !important;
}

[data-testid="stSidebar"] .bharattrip-dot {
    background: #FFB21A !important;
}

[data-testid="stSidebar"] .bharattrip-subtitle {
    color: #FFFFFF !important;
    letter-spacing: 1px;
}

/* INTERACTIVE SIDEBAR NAVIGATION */
[data-testid="stSidebar"] [data-testid="stRadio"] {
    margin-top: 8px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 9px 11px !important;
    border-radius: 9px !important;
    transition: background 0.2s ease, color 0.2s ease;
}

/* Hover effect */
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: rgba(255, 178, 26, 0.18) !important;
}

/* Active navigation item */
[data-testid="stSidebar"] [data-testid="stRadio"]
div[role="radiogroup"] label:has(input:checked) {
    background: #FFB21A !important;
    color: #263B66 !important;
    font-weight: 700 !important;
}

/* Keep selected item text dark */
[data-testid="stSidebar"] [data-testid="stRadio"]
div[role="radiogroup"] label:has(input:checked) p {
    color: #263B66 !important;
    font-weight: 700 !important;
}

/* Orange radio indicator */
[data-testid="stSidebar"] input[type="radio"] {
    accent-color: #FFB21A !important;
}


/* VIEW CASE BUTTON - ROYAL BLUE */
.st-key-bharattrip_view_case_button button {
    background: #3B5288 !important;
    color: #FFFFFF !important;
    border: 1px solid #3B5288 !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
}

.st-key-bharattrip_view_case_button button:hover {
    background: #293F70 !important;
    color: #FFFFFF !important;
    border-color: #293F70 !important;
    transform: translateY(-2px);
}

/* EXPORT REPORT BUTTON - GOLDEN ORANGE */
.st-key-bharattrip_export_case_button button {
    background: #FFB21A !important;
    color: #263B66 !important;
    border: 1px solid #FFB21A !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
}


/* FORCE VIEW CASE TEXT TO WHITE */
.st-key-bharattrip_view_case_button button,
.st-key-bharattrip_view_case_button button p,
.st-key-bharattrip_view_case_button button span {
    background-color: #3B5288 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border-color: #3B5288 !important;
    font-weight: 700 !important;
}

.st-key-bharattrip_view_case_button button:hover,
.st-key-bharattrip_view_case_button button:hover p,
.st-key-bharattrip_view_case_button button:hover span {
    background-color: #293F70 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}


/* EXCEL DOWNLOAD - ROYAL BLUE */
.st-key-bharattrip_excel_blue button {
    background: #3B5288 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #3B5288 !important;
    font-weight: 700 !important;
    border-radius: 10px !important;
}

.st-key-bharattrip_excel_blue button:hover {
    background: #293F70 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}


/* BHARATTRIP PROFESSIONAL ANIMATIONS */

@keyframes bharatFadeUp {
    from {
        opacity: 0;
        transform: translateY(16px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes bharatFadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}

/* KPI cards */
div[data-testid="stHtml"] > div {
    animation: bharatFadeUp 0.65s ease both;
    transition: transform 0.25s ease, box-shadow 0.25s ease;
}

div[data-testid="stHtml"] > div:hover {
    transform: translateY(-4px);
    box-shadow: 0 9px 22px rgba(38,59,102,0.13);
}

/* Charts and tables */
div[data-testid="stPlotlyChart"],
div[data-testid="stDataFrame"] {
    animation: bharatFadeIn 0.7s ease both;
}

/* Buttons */
.stButton button,
.stDownloadButton button {
    transition: all 0.25s ease !important;
}

.stButton button:hover,
.stDownloadButton button:hover {
    transform: translateY(-2px);
    box-shadow: 0 5px 14px rgba(38,59,102,0.16);
}

/* Sidebar */
section[data-testid="stSidebar"] [role="radiogroup"] label {
    transition: all 0.2s ease;
    border-radius: 8px;
}

section[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: rgba(255,178,26,0.15);
    transform: translateX(4px);
}

/* Main page */
.main .block-container {
    animation: bharatFadeIn 0.45s ease;
}

/* Accessibility */
@media (prefers-reduced-motion: reduce) {
    *,
    *::before,
    *::after {
        animation-duration: 0.01ms !important;
        transition-duration: 0.01ms !important;
    }
}


/* BHARATTRIP KPI CARD ANIMATION */

@keyframes bharatKpiEntrance {
    0% {
        opacity: 0;
        transform: translateY(22px) scale(0.98);
    }
    100% {
        opacity: 1;
        transform: translateY(0) scale(1);
    }
}

/* Target the Streamlit st.html component wrapper */
div[data-testid="stHtml"] {
    animation: bharatKpiEntrance 0.85s cubic-bezier(0.2, 0.7, 0.3, 1) both;
    transition: transform 0.3s ease, filter 0.3s ease;
}

/* Hover lift */
div[data-testid="stHtml"]:hover {
    transform: translateY(-4px);
    filter: drop-shadow(0 8px 12px rgba(38,59,102,0.12));
}

/* Slight stagger for KPI cards */
div[data-testid="stHorizontalBlock"] div[data-testid="stHtml"]:nth-child(1) {
    animation-delay: 0.08s;
}

div[data-testid="stHorizontalBlock"] div[data-testid="stHtml"]:nth-child(2) {
    animation-delay: 0.20s;
}

div[data-testid="stHorizontalBlock"] div[data-testid="stHtml"]:nth-child(3) {
    animation-delay: 0.32s;
}


/* CLICKABLE EXCEPTION KPI CARDS */

.st-key-exception_kpi_all button,
.st-key-exception_kpi_unique button {
    width: 100%;
    min-height: 160px;
    padding: 20px;
    border-radius: 16px;
    text-align: left;
    display: flex;
    align-items: center;
    justify-content: flex-start;
    white-space: pre-wrap;
    box-shadow: 0 4px 14px rgba(38,59,102,0.07);
    transition: transform 0.25s ease,
                box-shadow 0.25s ease;
}

.st-key-exception_kpi_all button {
    background: #EEF3FF !important;
    border: 1px solid #DCE6FA !important;
    color: #263B66 !important;
}

.st-key-exception_kpi_unique button {
    background: #FFF7E5 !important;
    border: 1px solid #F5E7C1 !important;
    color: #263B66 !important;
}

.st-key-exception_kpi_all button p,
.st-key-exception_kpi_unique button p {
    color: #263B66 !important;
    -webkit-text-fill-color: #263B66 !important;
    text-align: left !important;
    line-height: 1.55;
    width: 100%;
}

.st-key-exception_kpi_all button:hover,
.st-key-exception_kpi_unique button:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 22px rgba(38,59,102,0.14);
}

.st-key-exception_kpi_all button:focus,
.st-key-exception_kpi_unique button:focus {
    outline: 2px solid #FFB21A !important;
    outline-offset: 3px;
}


/* EXCEPTION KPI - PROFESSIONAL CLICKABLE DESIGN */

.st-key-exception_kpi_all button,
.st-key-exception_kpi_unique button {
    display: flex !important;
    width: 100% !important;
    min-height: 165px !important;
    padding: 20px 24px !important;
    align-items: flex-start !important;
    justify-content: center !important;
    border-radius: 16px !important;
    text-align: left !important;
    white-space: pre-wrap !important;
    transition: transform .25s ease, box-shadow .25s ease !important;
}

.st-key-exception_kpi_all button {
    background: #EEF3FF !important;
    border: 1px solid #DCE6FA !important;
    color: #263B66 !important;
}

.st-key-exception_kpi_unique button {
    background: #FFF7E5 !important;
    border: 1px solid #F5E7C1 !important;
    color: #263B66 !important;
}

.st-key-exception_kpi_all button > div,
.st-key-exception_kpi_unique button > div {
    display: block !important;
    width: 100% !important;
    text-align: left !important;
}

.st-key-exception_kpi_all button p,
.st-key-exception_kpi_unique button p {
    display: block !important;
    width: 100% !important;
    text-align: left !important;
    white-space: pre-line !important;
    line-height: 1.8 !important;
    color: #263B66 !important;
    -webkit-text-fill-color: #263B66 !important;
    margin: 3px 0 !important;
}

.st-key-exception_kpi_all button strong,
.st-key-exception_kpi_unique button strong {
    color: #263B66 !important;
    -webkit-text-fill-color: #263B66 !important;
    font-size: 29px !important;
    font-weight: 800 !important;
}

.st-key-exception_kpi_all button:hover,
.st-key-exception_kpi_unique button:hover {
    transform: translateY(-5px) !important;
    box-shadow: 0 10px 24px rgba(38,59,102,.13) !important;
}
\n
/* BHARATTRIP KPI ICONS */
.st-key-exception_kpi_all button,
.st-key-exception_kpi_unique button {
    text-align: left !important;
    justify-content: flex-start !important;
    font-size: 16px !important;
    line-height: 1.9 !important;
}

.st-key-exception_kpi_all button:hover,
.st-key-exception_kpi_unique button:hover {
    transform: translateY(-5px) !important;
    box-shadow: 0 10px 24px rgba(38,59,102,.15) !important;
}


/* BHARATTRIP ESCALATION INTERACTIVE KPI CARDS */

.st-key-escalation_kpi_all button,
.st-key-escalation_kpi_open button,
.st-key-escalation_kpi_age button {
    width: 100% !important;
    min-height: 155px !important;
    padding: 20px !important;
    display: block !important;
    text-align: left !important;
    white-space: pre-line !important;
    border-radius: 16px !important;
    line-height: 1.9 !important;
    transition: transform .25s ease, box-shadow .25s ease !important;
}

.st-key-escalation_kpi_all button,
.st-key-escalation_kpi_all button:hover {
    background: #EEF3FF !important;
    color: #263B66 !important;
    border: 1px solid #DCE6FA !important;
}

.st-key-escalation_kpi_open button,
.st-key-escalation_kpi_open button:hover {
    background: #FCEEEF !important;
    color: #A34450 !important;
    border: 1px solid #F3D9DC !important;
}

.st-key-escalation_kpi_age button,
.st-key-escalation_kpi_age button:hover {
    background: #FFF7E5 !important;
    color: #805900 !important;
    border: 1px solid #F5E7C1 !important;
}

.st-key-escalation_kpi_all button p,
.st-key-escalation_kpi_open button p,
.st-key-escalation_kpi_age button p {
    white-space: pre-line !important;
    text-align: left !important;
    line-height: 1.9 !important;
    color: #263B66 !important;
    -webkit-text-fill-color: #263B66 !important;
}

.st-key-escalation_kpi_all button:hover,
.st-key-escalation_kpi_open button:hover,
.st-key-escalation_kpi_age button:hover {
    transform: translateY(-5px) !important;
    box-shadow: 0 10px 22px rgba(38,59,102,.14) !important;
}
\n
/* ESCALATION KPI ACTION BUTTONS */
.st-key-escalation_kpi_all button {
    background:#3B5288 !important;
    color:#FFFFFF !important;
    border:1px solid #3B5288 !important;
}
.st-key-escalation_kpi_open button {
    background:#C45B65 !important;
    color:#FFFFFF !important;
    border:1px solid #C45B65 !important;
}
.st-key-escalation_kpi_age button {
    background:#FFB21A !important;
    color:#263B66 !important;
    border:1px solid #FFB21A !important;
}
.st-key-escalation_kpi_all button,
.st-key-escalation_kpi_open button,
.st-key-escalation_kpi_age button {
    min-height:42px;
    border-radius:9px;
    font-weight:700;
    transition:transform .2s ease, box-shadow .2s ease;
}
.st-key-escalation_kpi_all button:hover,
.st-key-escalation_kpi_open button:hover,
.st-key-escalation_kpi_age button:hover {
    transform:translateY(-2px);
    box-shadow:0 5px 13px rgba(38,59,102,.15);
}


/* FINAL BHARATTRIP ESCALATION KPI BUTTON DESIGN */

.st-key-escalation_kpi_all button,
.st-key-escalation_kpi_open button,
.st-key-escalation_kpi_age button {
    min-height: 44px !important;
    height: 44px !important;
    width: 100% !important;
    padding: 8px 14px !important;
    border-radius: 9px !important;
    font-size: 13px !important;
    font-weight: 700 !important;
    line-height: 1.2 !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    white-space: nowrap !important;
    transition: all 0.22s ease !important;
}

/* Royal blue button */
.st-key-escalation_kpi_all button,
.st-key-escalation_kpi_all button * {
    background-color: #3B5288 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* Rose button */
.st-key-escalation_kpi_open button,
.st-key-escalation_kpi_open button * {
    background-color: #C45B65 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* Golden orange button */
.st-key-escalation_kpi_age button,
.st-key-escalation_kpi_age button * {
    background-color: #FFB21A !important;
    color: #263B66 !important;
    -webkit-text-fill-color: #263B66 !important;
}

/* Hover effects */
.st-key-escalation_kpi_all button:hover,
.st-key-escalation_kpi_open button:hover,
.st-key-escalation_kpi_age button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 5px 13px rgba(38,59,102,0.16) !important;
}

/* Keyboard focus */
.st-key-escalation_kpi_all button:focus-visible,
.st-key-escalation_kpi_open button:focus-visible,
.st-key-escalation_kpi_age button:focus-visible {
    outline: 3px solid #FFB21A !important;
    outline-offset: 3px !important;
}


/* FORCE WHITE TEXT ON ESCALATION ACTION BUTTONS */

.st-key-escalation_kpi_all button,
.st-key-escalation_kpi_all button *,
.st-key-escalation_kpi_all button p,
.st-key-escalation_kpi_all button span,
.st-key-escalation_kpi_open button,
.st-key-escalation_kpi_open button *,
.st-key-escalation_kpi_open button p,
.st-key-escalation_kpi_open button span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.st-key-escalation_kpi_all button {
    background-color: #3B5288 !important;
}

.st-key-escalation_kpi_open button {
    background-color: #C45B65 !important;
}


/* BHARATTRIP EXCEPTION KPI ICON AND TYPOGRAPHY */

.st-key-exception_kpi_all button,
.st-key-exception_kpi_unique button {
    min-height: 165px !important;
    padding: 20px !important;
    border-radius: 16px !important;
    text-align: left !important;
    justify-content: flex-start !important;
    align-items: center !important;
    transition: transform .25s ease, box-shadow .25s ease !important;
}

/* Larger Material icons */
.st-key-exception_kpi_all button [data-testid="stIconMaterial"],
.st-key-exception_kpi_unique button [data-testid="stIconMaterial"] {
    width: 42px !important;
    height: 42px !important;
    min-width: 42px !important;
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    background: #FFFFFF !important;
    border-radius: 11px !important;
    font-size: 25px !important;
    margin-right: 8px !important;
}

.st-key-exception_kpi_all button [data-testid="stIconMaterial"] svg,
.st-key-exception_kpi_unique button [data-testid="stIconMaterial"] svg {
    width: 25px !important;
    height: 25px !important;
}

/* Clear, readable KPI typography */
.st-key-exception_kpi_all button strong,
.st-key-exception_kpi_unique button strong {
    font-size: 17px !important;
    font-weight: 750 !important;
    color: #263B66 !important;
    -webkit-text-fill-color: #263B66 !important;
}

.st-key-exception_kpi_all button p,
.st-key-exception_kpi_unique button p {
    font-size: 13px !important;
    line-height: 1.7 !important;
    text-align: left !important;
    color: #596579 !important;
    white-space: pre-line !important;
}

/* Hover interaction */
.st-key-exception_kpi_all button:hover,
.st-key-exception_kpi_unique button:hover {
    transform: translateY(-4px) !important;
    box-shadow: 0 9px 20px rgba(38,59,102,.13) !important;
}


/* EXCEPTION KPI - ICON AT TOP LEFT */

.st-key-exception_kpi_all button > div,
.st-key-exception_kpi_unique button > div {
    display: flex !important;
    flex-direction: column !important;
    align-items: flex-start !important;
    justify-content: flex-start !important;
    gap: 6px !important;
    width: 100% !important;
    text-align: left !important;
}

/* Material icon positioned above heading */
.st-key-exception_kpi_all button [data-testid="stIconMaterial"],
.st-key-exception_kpi_unique button [data-testid="stIconMaterial"] {
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    width: 40px !important;
    height: 40px !important;
    min-width: 40px !important;
    margin: 0 0 8px 0 !important;
    background: #FFFFFF !important;
    border-radius: 11px !important;
    align-self: flex-start !important;
}

.st-key-exception_kpi_all button [data-testid="stIconMaterial"] svg,
.st-key-exception_kpi_unique button [data-testid="stIconMaterial"] svg {
    width: 23px !important;
    height: 23px !important;
}

/* Card alignment */
.st-key-exception_kpi_all button,
.st-key-exception_kpi_unique button {
    min-height: 165px !important;
    padding: 20px !important;
    text-align: left !important;
    justify-content: flex-start !important;
}


/* EXCEPTION KPI CARD HOVER AND ACTION STYLING */

.exception-kpi-card:hover {
    transform:translateY(-3px);
    box-shadow:0 9px 20px rgba(38,59,102,.12);
}

.st-key-exception_kpi_all button,
.st-key-exception_kpi_unique button {
    background:transparent !important;
    border:none !important;
    color:#3B5288 !important;
    -webkit-text-fill-color:#3B5288 !important;
    font-size:12px !important;
    font-weight:650 !important;
    padding:5px 0 !important;
    min-height:30px !important;
    box-shadow:none !important;
    justify-content:flex-start !important;
}

.st-key-exception_kpi_all button:hover,
.st-key-exception_kpi_unique button:hover {
    color:#D99100 !important;
    -webkit-text-fill-color:#D99100 !important;
    background:transparent !important;
    transform:translateX(3px);
}
\n
/* EXCEPTION KPI CARD DESIGN */
.st-key-exception_kpi_card_all,
.st-key-exception_kpi_card_unique {
    border-radius:16px !important;
    padding:18px 20px 14px 20px !important;
    min-height:220px !important;
    border:1px solid #DCE6FA !important;
    box-shadow:0 4px 13px rgba(38,59,102,.07) !important;
    transition:transform .2s ease,box-shadow .2s ease !important;
}

.st-key-exception_kpi_card_all {
    background:#EEF3FF !important;
}

.st-key-exception_kpi_card_unique {
    background:#FFF7E5 !important;
    border-color:#F5E7C1 !important;
}

.st-key-exception_kpi_card_all:hover,
.st-key-exception_kpi_card_unique:hover {
    transform:translateY(-3px);
    box-shadow:0 9px 20px rgba(38,59,102,.13) !important;
}

/* Explore buttons contained within their respective cards */
.st-key-exception_kpi_card_all .stButton button {
    background:#3B5288 !important;
    color:#FFFFFF !important;
    border:1px solid #3B5288 !important;
    border-radius:9px !important;
    font-weight:700 !important;
    min-height:40px !important;
}

.st-key-exception_kpi_card_all .stButton button p {
    color:#FFFFFF !important;
}

.st-key-exception_kpi_card_unique .stButton button {
    background:#FFB21A !important;
    color:#263B66 !important;
    border:1px solid #FFB21A !important;
    border-radius:9px !important;
    font-weight:700 !important;
    min-height:40px !important;
}

.st-key-exception_kpi_card_unique .stButton button p {
    color:#263B66 !important;
}

.st-key-exception_kpi_card_all .stButton button:hover,
.st-key-exception_kpi_card_unique .stButton button:hover {
    filter:brightness(.94);
    transform:translateY(-1px);
}
\n
/* ============================================
   BHARATTRIP EXCEPTION KPI FINAL PRESENTATION
============================================ */

/* Card shells */
.st-key-exception_kpi_card_all,
.st-key-exception_kpi_card_unique {
    border-radius:16px !important;
    padding:18px 20px 12px 20px !important;
    min-height:205px !important;
    box-sizing:border-box !important;
    box-shadow:0 3px 12px rgba(38,59,102,.06) !important;
    transition:transform .22s ease,
               box-shadow .22s ease !important;
}

.st-key-exception_kpi_card_all {
    background:#EEF3FF !important;
    border:1px solid #DCE6FA !important;
}

.st-key-exception_kpi_card_unique {
    background:#FFF7E5 !important;
    border:1px solid #F5E7C1 !important;
}

/* Card hover */
.st-key-exception_kpi_card_all:hover,
.st-key-exception_kpi_card_unique:hover {
    transform:translateY(-3px) !important;
    box-shadow:0 9px 20px rgba(38,59,102,.12) !important;
}

/* Compact action buttons */
.st-key-exception_kpi_card_all
.st-key-exception_kpi_all button,
.st-key-exception_kpi_card_unique
.st-key-exception_kpi_unique button {
    min-height:34px !important;
    height:34px !important;
    width:100% !important;
    padding:4px 9px !important;
    border-radius:8px !important;
    font-size:12px !important;
    font-weight:700 !important;
    transition:all .22s ease !important;
}

/* Explore matching - royal blue */
.st-key-exception_kpi_card_all
.st-key-exception_kpi_all button,
.st-key-exception_kpi_card_all
.st-key-exception_kpi_all button p,
.st-key-exception_kpi_card_all
.st-key-exception_kpi_all button span {
    background:#3B5288 !important;
    color:#FFFFFF !important;
    -webkit-text-fill-color:#FFFFFF !important;
    border:1px solid #3B5288 !important;
}

/* Explore unique - dark gold */
.st-key-exception_kpi_card_unique
.st-key-exception_kpi_unique button,
.st-key-exception_kpi_card_unique
.st-key-exception_kpi_unique button p,
.st-key-exception_kpi_card_unique
.st-key-exception_kpi_unique button span {
    background:#A66B00 !important;
    color:#FFFFFF !important;
    -webkit-text-fill-color:#FFFFFF !important;
    border:1px solid #A66B00 !important;
}

/* Button hover */
.st-key-exception_kpi_card_all
.st-key-exception_kpi_all button:hover,
.st-key-exception_kpi_card_unique
.st-key-exception_kpi_unique button:hover {
    transform:translateY(-2px) !important;
    box-shadow:0 5px 12px rgba(38,59,102,.15) !important;
}
\n</style>
""", unsafe_allow_html=True)


DATA_FOLDER = "bharattrip_dashboard_data"

# =========================================================
# PREMIUM UI STYLING
# =========================================================

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background-color: #F5F7FB;
    }

    [data-testid="stSidebar"] {
        background-color: #101D35;
    }

    [data-testid="stSidebar"] * {
        color: #EAF0FA !important;
    }

    .brand-title {
        font-size: 25px;
        font-weight: 800;
        color: #FFFFFF;
        letter-spacing: -0.8px;
    }

    .brand-subtitle {
        color: #AAB8CE;
        font-size: 12px;
        margin-bottom: 25px;
    }

    .main-header {
        font-size: 30px;
        font-weight: 800;
        color: #14243E;
        letter-spacing: -1px;
        margin-bottom: 2px;
    }

    .main-subtitle {
        color: #718096;
        font-size: 13px;
        margin-bottom: 22px;
    }

    .section-label {
        color: #738198;
        font-size: 11px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    .metric-card {
        background: #FFFFFF;
        border: 1px solid #E7ECF3;
        border-radius: 13px;
        padding: 19px 20px;
        min-height: 112px;
        box-shadow: 0 3px 12px rgba(20,36,62,0.035);
    }

    .metric-label {
        color: #718096;
        font-size: 12px;
        font-weight: 600;
    }

    .metric-value {
        color: #14243E;
        font-size: 29px;
        font-weight: 800;
        margin-top: 7px;
    }

    .metric-note {
        color: #8A96A8;
        font-size: 11px;
        margin-top: 3px;
    }

    .info-card {
        background: #FFFFFF;
        border: 1px solid #E7ECF3;
        border-radius: 13px;
        padding: 18px;
        margin-bottom: 12px;
    }

    .stButton button {
        border-radius: 8px;
        font-weight: 600;
    }

    [data-testid="stMetric"] {
        background: white;
        border: 1px solid #E7ECF3;
        padding: 14px;
        border-radius: 12px;
    }

    h1, h2, h3 {
        color: #14243E !important;
    }

    .footer {
        color: #8A96A8;
        font-size: 11px;
        text-align: center;
        padding: 22px 0 8px 0;
    }

    div[data-testid="stDataFrame"] {
        border: 1px solid #E7ECF3;
        border-radius: 10px;
        overflow: hidden;
    }

/* BHARATTRIP KPI EXPLORE BUTTON COLORS START */

/* Common button styling */
.st-key-kpi_support button,
.st-key-kpi_finance button,
.st-key-kpi_all_escalations button,
.st-key-kpi_open_escalations button,
.st-key-kpi_exceptions button,
.st-key-kpi_case_reviews button {
    width: 100% !important;
    min-height: 36px !important;
    height: 36px !important;
    border-radius: 8px !important;
    font-size: 12px !important;
    font-weight: 650 !important;
    letter-spacing: .15px !important;
    box-shadow: 0 2px 5px rgba(38,59,102,.08) !important;
    transition: background .2s ease,
                transform .2s ease,
                box-shadow .2s ease !important;
}

/* Force readable white button text */
.st-key-kpi_support button p,
.st-key-kpi_finance button p,
.st-key-kpi_all_escalations button p,
.st-key-kpi_open_escalations button p,
.st-key-kpi_exceptions button p,
.st-key-kpi_case_reviews button p {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    font-weight: 650 !important;
}

/* Support - Royal Blue */
.st-key-kpi_support button {
    background: #3B5288 !important;
    border: 1px solid #3B5288 !important;
    color: #FFFFFF !important;
}

/* Finance - Deep Gold */
.st-key-kpi_finance button {
    background: #A66B00 !important;
    border: 1px solid #A66B00 !important;
    color: #FFFFFF !important;
}

/* Total Escalations - Slate */
.st-key-kpi_all_escalations button {
    background: #52657C !important;
    border: 1px solid #52657C !important;
    color: #FFFFFF !important;
}

/* Open Escalations - Muted Red */
.st-key-kpi_open_escalations button {
    background: #A94758 !important;
    border: 1px solid #A94758 !important;
    color: #FFFFFF !important;
}

/* Exceptions - Deep Amber */
.st-key-kpi_exceptions button {
    background: #946200 !important;
    border: 1px solid #946200 !important;
    color: #FFFFFF !important;
}

/* AI Reviews - Indigo */
.st-key-kpi_case_reviews button {
    background: #4F5D95 !important;
    border: 1px solid #4F5D95 !important;
    color: #FFFFFF !important;
}

/* Hover effects */
.st-key-kpi_support button:hover {
    background: #304574 !important;
    transform: translateY(-2px) !important;
}

.st-key-kpi_finance button:hover {
    background: #875700 !important;
    transform: translateY(-2px) !important;
}

.st-key-kpi_all_escalations button:hover {
    background: #40536A !important;
    transform: translateY(-2px) !important;
}

.st-key-kpi_open_escalations button:hover {
    background: #913747 !important;
    transform: translateY(-2px) !important;
}

.st-key-kpi_exceptions button:hover {
    background: #805300 !important;
    transform: translateY(-2px) !important;
}

.st-key-kpi_case_reviews button:hover {
    background: #3F4D83 !important;
    transform: translateY(-2px) !important;
}

/* BHARATTRIP KPI EXPLORE BUTTON COLORS END */


/* AI CASE REVIEW KPI DESIGN START */

/* Three KPI card surfaces */
.st-key-ai_case_kpi_reviewed,
.st-key-ai_case_kpi_categories,
.st-key-ai_case_kpi_age {
    border-radius: 15px !important;
    padding: 17px 18px !important;
    min-height: 181px !important;
    box-sizing: border-box !important;
    box-shadow: 0 3px 12px rgba(38,59,102,.06) !important;
    transition: transform .22s ease,
                box-shadow .22s ease !important;
}

/* Individual card backgrounds */
.st-key-ai_case_kpi_reviewed {
    background: #EEF3FF !important;
    border: 1px solid #DCE6FA !important;
}

.st-key-ai_case_kpi_categories {
    background: #FFF7E5 !important;
    border: 1px solid #F3E5C2 !important;
}

.st-key-ai_case_kpi_age {
    background: #FCEFF0 !important;
    border: 1px solid #F3DDE1 !important;
}

/* Subtle card movement */
.st-key-ai_case_kpi_reviewed:hover,
.st-key-ai_case_kpi_categories:hover,
.st-key-ai_case_kpi_age:hover {
    transform: translateY(-3px) !important;
    box-shadow: 0 9px 20px rgba(38,59,102,.11) !important;
}

/* Internal layout */
.ai-case-kpi-content {
    font-family: Inter, Arial, sans-serif;
    min-height: 143px;
    display: flex;
    flex-direction: column;
    align-items: flex-start;
}

/* Icon containers */
.ai-case-kpi-icon {
    width: 42px;
    height: 42px;
    border-radius: 11px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 23px;
    font-weight: 800;
    margin-bottom: 14px;
    animation: aiCaseKpiIconIn .45s ease both;
}

.reviewed-icon {
    background: #DCE6FF;
    color: #3B5288;
}

.category-icon {
    background: #FFECC0;
    color: #A66B00;
}

.age-icon {
    background: #F8DDE1;
    color: #B45363;
}

/* Labels */
.ai-case-kpi-label {
    color: #596579;
    font-size: 12px;
    font-weight: 750;
    letter-spacing: .35px;
    margin-bottom: 5px;
}

/* Values */
.ai-case-kpi-value {
    color: #263B66;
    font-size: 30px;
    line-height: 1.2;
    font-weight: 800;
    letter-spacing: -.5px;
    margin-bottom: 7px;
    animation: aiCaseKpiValueIn .55s ease both;
}

/* Descriptions */
.ai-case-kpi-note {
    color: #728096;
    font-size: 11px;
    line-height: 1.4;
    font-weight: 450;
}

/* Entrance animations */
@keyframes aiCaseKpiIconIn {
    from {
        opacity: 0;
        transform: scale(.8);
    }
    to {
        opacity: 1;
        transform: scale(1);
    }
}

@keyframes aiCaseKpiValueIn {
    from {
        opacity: 0;
        transform: translateY(5px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* AI CASE REVIEW KPI DESIGN END */


/* BHARATTRIP CLOSE EXPLORER BUTTON START */

.st-key-close_record_explorer button {
    background-color: #3B5288 !important;
    color: #FFFFFF !important;
    border: 1px solid #3B5288 !important;
    border-radius: 8px !important;
    min-height: 36px !important;
    font-weight: 650 !important;
    transition: all .2s ease !important;
}

.st-key-close_record_explorer button p,
.st-key-close_record_explorer button span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.st-key-close_record_explorer button:hover {
    background-color: #304574 !important;
    border-color: #304574 !important;
    color: #FFFFFF !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 10px rgba(38,59,102,.15) !important;
}

/* BHARATTRIP CLOSE EXPLORER BUTTON END */


/* BHARATTRIP FILTERED CSV BUTTON START */

.st-key-bharattrip_bulk_csv button {
    background-color: #3B5288 !important;
    color: #FFFFFF !important;
    border: 1px solid #3B5288 !important;
    border-radius: 8px !important;
    font-weight: 650 !important;
    min-height: 36px !important;
    transition: all .2s ease !important;
}

.st-key-bharattrip_bulk_csv button p,
.st-key-bharattrip_bulk_csv button span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.st-key-bharattrip_bulk_csv button:hover {
    background-color: #304574 !important;
    border-color: #304574 !important;
    color: #FFFFFF !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 10px rgba(38,59,102,.15) !important;
}

/* BHARATTRIP FILTERED CSV BUTTON END */


/* BHARATTRIP INVESTIGATION METRIC CARDS START */

/* Card surfaces */
.st-key-investigation_metric_card_refund,
.st-key-investigation_metric_card_age,
.st-key-investigation_metric_card_agent,
.st-key-investigation_metric_card_channel {
    border-radius: 14px !important;
    border: 1px solid #DFE5EF !important;
    padding: 16px 15px 12px 15px !important;
    min-height: 220px !important;
    box-sizing: border-box !important;
    box-shadow: 0 3px 12px rgba(38,59,102,.06) !important;
    transition: transform .22s ease,
                box-shadow .22s ease !important;
}

/* Individual card backgrounds */
.st-key-investigation_metric_card_refund {
    background: #EEF3FF !important;
    border-color: #DCE6FA !important;
}

.st-key-investigation_metric_card_age {
    background: #FFF7E5 !important;
    border-color: #F3E5C2 !important;
}

.st-key-investigation_metric_card_agent {
    background: #F1F4F8 !important;
    border-color: #E0E6ED !important;
}

.st-key-investigation_metric_card_channel {
    background: #EEF1FB !important;
    border-color: #DDE3F5 !important;
}

/* Card hover */
.st-key-investigation_metric_card_refund:hover,
.st-key-investigation_metric_card_age:hover,
.st-key-investigation_metric_card_agent:hover,
.st-key-investigation_metric_card_channel:hover {
    transform: translateY(-3px) !important;
    box-shadow: 0 9px 19px rgba(38,59,102,.11) !important;
}

/* Card content */
.investigation-metric-content {
    min-height: 137px;
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    font-family: Inter, Arial, sans-serif;
}

/* Icon containers */
.investigation-metric-icon {
    width: 40px;
    height: 40px;
    border-radius: 11px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 20px;
    font-weight: 800;
    margin-bottom: 13px;
}

/* Labels */
.investigation-metric-label {
    color: #596579;
    font-size: 11px;
    font-weight: 750;
    letter-spacing: .35px;
    margin-bottom: 6px;
}

/* Values */
.investigation-metric-value {
    color: #263B66;
    font-size: 19px;
    font-weight: 800;
    line-height: 1.35;
    overflow-wrap: anywhere;
    margin-bottom: 6px;
}

/* Descriptions */
.investigation-metric-note {
    color: #728096;
    font-size: 10px;
    line-height: 1.4;
}

/* Explore buttons - common styling */
.st-key-investigation_metric_action_refund button,
.st-key-investigation_metric_action_age button,
.st-key-investigation_metric_action_agent button,
.st-key-investigation_metric_action_channel button {
    width: 100% !important;
    min-height: 34px !important;
    height: 34px !important;
    border-radius: 8px !important;
    font-size: 11px !important;
    font-weight: 700 !important;
    transition: all .2s ease !important;
}

/* White button text */
.st-key-investigation_metric_action_refund button p,
.st-key-investigation_metric_action_age button p,
.st-key-investigation_metric_action_agent button p,
.st-key-investigation_metric_action_channel button p {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* Refund - royal blue */
.st-key-investigation_metric_action_refund button {
    background: #3B5288 !important;
    border: 1px solid #3B5288 !important;
    color: #FFFFFF !important;
}

/* Age - deep gold */
.st-key-investigation_metric_action_age button {
    background: #A66B00 !important;
    border: 1px solid #A66B00 !important;
    color: #FFFFFF !important;
}

/* Agent - slate */
.st-key-investigation_metric_action_agent button {
    background: #52657C !important;
    border: 1px solid #52657C !important;
    color: #FFFFFF !important;
}

/* Channel - indigo */
.st-key-investigation_metric_action_channel button {
    background: #4F5D95 !important;
    border: 1px solid #4F5D95 !important;
    color: #FFFFFF !important;
}

/* Button hover */
.st-key-investigation_metric_action_refund button:hover,
.st-key-investigation_metric_action_age button:hover,
.st-key-investigation_metric_action_agent button:hover,
.st-key-investigation_metric_action_channel button:hover {
    filter: brightness(.88) !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 9px rgba(38,59,102,.14) !important;
}

/* BHARATTRIP INVESTIGATION METRIC CARDS END */


/* EXCEPTION CLOSE EXPLORER BLUE START */

.st-key-close_exception_kpi_drilldown button {
    background-color: #3B5288 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #3B5288 !important;
    border-radius: 8px !important;
    min-height: 36px !important;
    font-size: 12px !important;
    font-weight: 700 !important;
    transition: all .2s ease !important;
}

.st-key-close_exception_kpi_drilldown button p,
.st-key-close_exception_kpi_drilldown button span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.st-key-close_exception_kpi_drilldown button:hover {
    background-color: #304574 !important;
    border-color: #304574 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 10px rgba(38,59,102,.15) !important;
}

/* EXCEPTION CLOSE EXPLORER BLUE END */


/* RELATED CASE EXPLORER CLOSE BUTTON START */

.st-key-close_investigation_metric_explorer button {
    background-color: #3B5288 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #3B5288 !important;
    border-radius: 8px !important;
    min-height: 36px !important;
    font-size: 12px !important;
    font-weight: 700 !important;
    transition: all .2s ease !important;
}

.st-key-close_investigation_metric_explorer button p,
.st-key-close_investigation_metric_explorer button span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.st-key-close_investigation_metric_explorer button:hover {
    background-color: #304574 !important;
    border-color: #304574 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 10px rgba(38,59,102,.15) !important;
}

/* RELATED CASE EXPLORER CLOSE BUTTON END */


/* RELATED CASE EXPLORER BUTTON START */

.st-key-close_related_case_explorer button {
    background-color: #3B5288 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #3B5288 !important;
    border-radius: 8px !important;
    min-height: 36px !important;
    font-size: 12px !important;
    font-weight: 700 !important;
    transition: all .2s ease !important;
}

.st-key-close_related_case_explorer button p,
.st-key-close_related_case_explorer button span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.st-key-close_related_case_explorer button:hover {
    background-color: #304574 !important;
    border-color: #304574 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 10px rgba(38,59,102,.15) !important;
}

/* RELATED CASE EXPLORER BUTTON END */


/* EXECUTIVE OVERVIEW CLOSE RECORD EXPLORER START */
.st-key-close_record_explorer button {
    background-color: #3B5288 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #3B5288 !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
}

.st-key-close_record_explorer button p,
.st-key-close_record_explorer button span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.st-key-close_record_explorer button:hover {
    background-color: #304574 !important;
    border-color: #304574 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}
/* EXECUTIVE OVERVIEW CLOSE RECORD EXPLORER END */


/* ALL FILTERED ESCALATIONS CLOSE BUTTON START */
.st-key-close_escalation_kpi_explorer button {
    background-color: #3B5288 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #3B5288 !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
}

.st-key-close_escalation_kpi_explorer button p,
.st-key-close_escalation_kpi_explorer button span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.st-key-close_escalation_kpi_explorer button:hover {
    background-color: #304574 !important;
    border-color: #304574 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}
/* ALL FILTERED ESCALATIONS CLOSE BUTTON END */

</style>
""", unsafe_allow_html=True)


# =========================================================
# DATA LOADING
# =========================================================

@st.cache_data
def load_data(filename):
    path = os.path.join(DATA_FOLDER, filename)

    if not os.path.exists(path):
        return pd.DataFrame()

    try:
        return pd.read_csv(path)
    except Exception:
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

DATASETS = {
    "Support": support,
    "Finance": finance,
    "Reconciliation": reconciliation,
    "Exceptions": exceptions,
    "Escalations": escalations,
    "AI Case Reviews": case_reviews
}


# =========================================================
# HELPER FUNCTIONS
# =========================================================





def metric_card(label, value, note="", icon=None, accent="#3B5288"):

    palettes = {
        "SUPPORT RECORDS": ("#EEF3FF", "#3B5288", "▦"),
        "FINANCE RECORDS": ("#FFF7E5", "#D99A00", "₹"),
        "TOTAL ESCALATIONS": ("#F0F2FA", "#3B5288", "↗"),
        "OPEN ESCALATIONS": ("#FCEEEF", "#C45B65", "!"),
        "EXCEPTION RECORDS": ("#FFF7E5", "#D99A00", "⚑"),
        "AI REVIEWED CASES": ("#EEF3FF", "#3B5288", "✦")
    }

    bg, icon_color, default_icon = palettes.get(
        str(label).upper(),
        ("#F0F2FA", accent, "●")
    )

    import html

    safe_label = html.escape(str(label))
    safe_value = html.escape(str(value))
    safe_note = html.escape(str(note))
    safe_icon = html.escape(str(icon if icon else default_icon))

    st.html(f"""
    <div style="
        background:{bg};
        border:1px solid #E2E7F0;
        border-radius:17px;
        padding:20px;
        min-height:155px;
        box-shadow:0 4px 14px rgba(38,59,102,0.07);
        margin-bottom:12px;
        font-family:Arial,sans-serif;
        box-sizing:border-box;
    ">
        <div style="
            width:42px;
            height:42px;
            display:flex;
            align-items:center;
            justify-content:center;
            background:rgba(255,255,255,0.75);
            border-radius:12px;
            color:{icon_color};
            font-size:23px;
            font-weight:700;
            margin-bottom:13px;
        ">{safe_icon}</div>

        <div style="
            color:#687386;
            font-size:14px;
            font-weight:600;
        ">{safe_label}</div>

        <div style="
            color:#263B66;
            font-size:34px;
            font-weight:750;
            line-height:1.3;
            margin-top:7px;
        ">{safe_value}</div>

        <div style="
            color:#687386;
            font-size:13px;
            margin-top:7px;
        ">{safe_note}</div>
    </div>
    """)

def section_header(title, subtitle=None):
    st.markdown(f"## {title}")
    if subtitle:
        st.caption(subtitle)


def download_csv(dataframe, filename, label="Download CSV"):
    if dataframe is not None and not dataframe.empty:
        st.download_button(
            label,
            dataframe.to_csv(index=False).encode("utf-8"),
            file_name=filename,
            mime="text/csv",
            use_container_width=True
        )


def download_excel(sheets, filename, label="Download Excel Report"):
    buffer = io.BytesIO()

    try:
        with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
            for sheet_name, dataframe in sheets.items():
                if dataframe is not None and not dataframe.empty:
                    dataframe.to_excel(
                        writer,
                        sheet_name=sheet_name[:31],
                        index=False
                    )

        st.download_button(
            label,
            buffer.getvalue(),
            file_name=filename,
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
            key="bharattrip_excel_blue"
        )

    except Exception as error:
        st.error(f"Could not prepare Excel report: {error}")


def searchable_filter(dataframe, search_columns, label="Search records"):
    query = st.text_input(label, placeholder="Enter Refund ID, agent or keyword...")

    if query and not dataframe.empty:
        available = [
            column for column in search_columns
            if column in dataframe.columns
        ]

        if available:
            mask = dataframe[available].astype(str).apply(
                lambda column: column.str.contains(
                    query, case=False, na=False
                )
            ).any(axis=1)

            return dataframe[mask]

    return dataframe


def styled_chart(fig):
    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(
            family="Inter",
            color="#34445E",
            size=12
        ),
        margin=dict(l=15, r=15, t=45, b=15),
        legend_title_text=""
    )
    return fig


def open_escalations(dataframe):
    if "Escalation_Status" not in dataframe.columns:
        return pd.DataFrame()

    return dataframe[
        dataframe["Escalation_Status"].astype(str).str.lower() == "open"
    ]


# =========================================================
# SIDEBAR NAVIGATION
# =========================================================

with st.sidebar:

    st.markdown("""
    <div class="bharattrip-brand">
        <div class="bharattrip-wordmark">
            <span class="bharattrip-dot"></span>
            <span class="bharat-text">Bharat</span><span class="trip-text">Trip</span>
        </div>
        <div class="bharattrip-subtitle">
            REFUND INTELLIGENCE PLATFORM
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    page = st.radio(
        "WORKSPACE",
        [
            "Executive Overview",
            "Refund Reconciliation",
            "Exception Intelligence",
            "Escalation Control Tower",
            "AI Case Review"
        ],
        label_visibility="visible"
    )

    st.markdown("---")

    st.markdown("**DATA HEALTH**")

    for name, dataframe in DATASETS.items():
        if not dataframe.empty:
            st.markdown(f"🟢 {name}")
        else:
            st.markdown(f"🔴 {name}")

    st.markdown("---")

    st.caption("BharatTrip Internal Operations")
    st.caption("AI-assisted decision support")


# =========================================================

# EXECUTIVE OVERVIEW

if page == "Executive Overview":

    st.markdown(
        '<div class="main-header">Operations Overview</div>'
        '<div class="main-subtitle">'
        'A consolidated view of refund operations, reconciliation '
        'and escalation performance.'
        '</div>',
        unsafe_allow_html=True
    )

    opened = open_escalations(escalations)

    # -----------------------------------------------------
    # INTERACTIVE KPI CARDS
    # -----------------------------------------------------

    kpis = [
        ("SUPPORT RECORDS", len(support), "Support tracker",
         "support", "Explore Support"),
        ("FINANCE RECORDS", len(finance), "Finance tracker",
         "finance", "Explore Finance"),
        ("TOTAL ESCALATIONS", len(escalations), "All recorded cases",
         "all_escalations", "Explore Escalations"),
        ("OPEN ESCALATIONS", len(opened), "Requires follow-up",
         "open_escalations", "Explore Open Cases"),
        ("EXCEPTION RECORDS", len(exceptions), "Detected exceptions",
         "exceptions", "Explore Exceptions"),
        ("AI REVIEWED CASES", len(case_reviews), "Open cases classified",
         "case_reviews", "Explore AI Reviews")
    ]

    card_colors = [
        ("#EEF3FF", "#3B5288", "▦"),
        ("#FFF7E5", "#D99A00", "₹"),
        ("#F0F2FA", "#3B5288", "↗"),
        ("#FCEEEF", "#C45B65", "!"),
        ("#FFF7E5", "#D99A00", "⚑"),
        ("#EEF3FF", "#3B5288", "✦")
    ]

    for row_start in (0, 3):
        cols = st.columns(3)

        for col, item, palette in zip(
            cols,
            kpis[row_start:row_start + 3],
            card_colors[row_start:row_start + 3]
        ):
            label, value, note, key, button_label = item
            bg, accent, icon = palette

            with col:
                st.html(f"""
                <div class="interactive-kpi"
                     style="background:{bg};
                            border:1px solid #DCE3EF;
                            border-radius:16px;
                            padding:19px;
                            min-height:145px;
                            box-shadow:0 4px 14px rgba(38,59,102,.07);
                            transition:transform .22s ease,
                                       box-shadow .22s ease;">
                    <div style="font-size:25px;color:{accent};">
                        {icon}
                    </div>
                    <div style="font-size:13px;color:#687386;
                                font-weight:650;margin-top:9px;">
                        {label}
                    </div>
                    <div style="font-size:33px;color:#263B66;
                                font-weight:800;margin-top:5px;">
                        {value:,}
                    </div>
                    <div style="font-size:12px;color:#687386;
                                margin-top:4px;">
                        {note}
                    </div>
                </div>
                """)

                if st.button(
                    button_label,
                    key=f"kpi_{key}",
                    use_container_width=True
                ):
                    st.session_state["overview_drilldown"] = key

    # -----------------------------------------------------
    # KPI DRILL-DOWN
    # -----------------------------------------------------

    drilldown = st.session_state.get("overview_drilldown")

    drilldown_data = {
        "support": ("Support Records", support),
        "finance": ("Finance Records", finance),
        "all_escalations": ("All Escalations", escalations),
        "open_escalations": ("Open Escalations", opened),
        "exceptions": ("Exception Records", exceptions),
        "case_reviews": ("AI Reviewed Cases", case_reviews)
    }

    if drilldown in drilldown_data:
        drill_title, drill_df = drilldown_data[drilldown]

        st.markdown("---")
        st.markdown(f"### {drill_title} — Record Explorer")

        search_text = st.text_input(
            "Search these records",
            key="overview_drill_search",
            placeholder="Search Refund ID, agent, escalation ID..."
        )

        if search_text and not drill_df.empty:
            mask = drill_df.astype(str).apply(
                lambda c: c.str.contains(
                    search_text, case=False, na=False
                )
            ).any(axis=1)
            drill_df = drill_df[mask]

        st.caption(f"{len(drill_df):,} matching records")

        st.dataframe(
            drill_df,
            use_container_width=True,
            hide_index=True
        )

        download_csv(
            drill_df,
            f"BharatTrip_{drill_title.replace(' ', '_')}.csv"
        )

        if st.button("Close record explorer", key="close_record_explorer"):
            st.session_state.pop("overview_drilldown", None)
            st.rerun()

    # -----------------------------------------------------
    # INTERACTIVE OPERATIONAL CHARTS
    # -----------------------------------------------------

    st.markdown("---")
    st.markdown("### Operational Insights")
    st.caption(
        "Select a chart item to investigate its underlying records."
    )

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:

        if not exception_summary.empty:

            fig = px.bar(
                exception_summary,
                x="Unique_Refund_IDs",
                y="Exception_Type",
                orientation="h",
                title="Exception Distribution",
                labels={
                    "Unique_Refund_IDs": "Unique Refund IDs",
                    "Exception_Type": "Exception"
                },
                color="Unique_Refund_IDs",
                color_continuous_scale=[
                    "#B7D5E8", "#3B5288", "#244B78"
                ],
                custom_data=["Exception_Type"]
            )

            fig.update_layout(
                yaxis={"categoryorder": "total ascending"},
                clickmode="event+select",
                height=440
            )

            exception_event = st.plotly_chart(
                styled_chart(fig),
                use_container_width=True,
                key="overview_exception_chart",
                on_select="rerun",
                selection_mode="points"
            )

            selected_points = exception_event.selection.points

            if selected_points:
                selected_type = selected_points[0].get(
                    "y",
                    selected_points[0].get("customdata", [None])[0]
                )

                if selected_type:
                    st.markdown("#### Selected Exception Records")

                    selected_records = exceptions[
                        exceptions["Exception_Type"].astype(str)
                        == str(selected_type)
                    ]

                    st.caption(f"Category: {selected_type}")

                    st.dataframe(
                        selected_records,
                        use_container_width=True,
                        hide_index=True
                    )

                    download_csv(
                        selected_records,
                        "BharatTrip_Selected_Exception_Records.csv"
                    )

    with chart_col2:

        if not escalations.empty and "Priority" in escalations.columns:

            priority_counts = (
                escalations["Priority"]
                .value_counts()
                .rename_axis("Priority")
                .reset_index(name="Cases")
            )

            fig = px.pie(
                priority_counts,
                names="Priority",
                values="Cases",
                hole=0.62,
                title="Escalation Priority Mix",
                color="Priority",
                color_discrete_map={
                    "High": "#C45B65",
                    "Medium": "#E7B65C",
                    "Normal": "#20A69A",
                    "Resolved": "#3B5288"
                }
            )

            fig.update_traces(
                textposition="inside",
                textinfo="percent+label",
                hovertemplate=(
                    "<b>%{label}</b><br>"
                    "Cases: %{value}<br>"
                    "Share: %{percent}<extra></extra>"
                )
            )

            fig.update_layout(
                height=440,
                clickmode="event+select"
            )

            priority_event = st.plotly_chart(
                styled_chart(fig),
                use_container_width=True,
                key="overview_priority_chart",
                on_select="rerun",
                selection_mode="points"
            )

            selected_points = priority_event.selection.points

            if selected_points:
                selected_priority = selected_points[0].get("label")

                if selected_priority:
                    st.markdown("#### Selected Escalations")

                    selected_records = escalations[
                        escalations["Priority"].astype(str)
                        == str(selected_priority)
                    ]

                    st.caption(f"Priority: {selected_priority}")

                    st.dataframe(
                        selected_records,
                        use_container_width=True,
                        hide_index=True
                    )

                    download_csv(
                        selected_records,
                        "BharatTrip_Selected_Escalations.csv"
                    )

    # -----------------------------------------------------
    # OLDEST OPEN CASES
    # -----------------------------------------------------

    st.markdown("---")
    st.markdown("### Escalation Queue — Oldest Cases")

    if not opened.empty:

        oldest = opened.sort_values(
            "Escalation_Age_Days",
            ascending=False
        ).head(10)

        display_columns = [
            c for c in [
                "Escalation ID",
                "Normalized_Refund_ID",
                "Agent / Team",
                "Escalation_Age_Days",
                "Priority",
                "Complaint"
            ] if c in oldest.columns
        ]

        st.dataframe(
            oldest[display_columns],
            use_container_width=True,
            hide_index=True
        )

        download_csv(
            oldest[display_columns],
            "BharatTrip_Oldest_Open_Cases.csv"
        )

    st.info(
        "Operational figures represent the uploaded assessment workbook "
        "snapshot. They are not live transaction or payment data."
    )


# REFUND RECONCILIATION
# =========================================================

elif page == "Refund Reconciliation":

    section_header(
        "Refund Reconciliation",
        "Investigate differences between Support and Finance records."
    )

    if not reconciliation.empty:
        st.markdown("### Reconciliation Summary")

        st.dataframe(
            reconciliation,
            use_container_width=True,
            hide_index=True
        )

    tabs = st.tabs([
        "Support Only",
        "Finance Only",
        "Unmatched Escalations",
        "Revised References",
        "Support Data",
        "Finance Data"
    ])

    with tabs[0]:
        section_header("Support-only references")
        filtered = searchable_filter(
            support_only,
            ["Normalized_Refund_ID", "Refund_ID", "Ticket ID"],
            "Search Support-only records"
        )
        st.dataframe(filtered, use_container_width=True, hide_index=True)
        download_csv(filtered, "Support_Only_Report.csv")

    with tabs[1]:
        section_header("Finance-only references")
        filtered = searchable_filter(
            finance_only,
            ["Normalized_Refund_ID", "Refund_ID", "Ref No"],
            "Search Finance-only records"
        )
        st.dataframe(filtered, use_container_width=True, hide_index=True)
        download_csv(filtered, "Finance_Only_Report.csv")

    with tabs[2]:
        section_header("Escalations not found in Support")
        filtered = searchable_filter(
            unmatched_escalations,
            ["Normalized_Refund_ID", "Refund_ID"],
            "Search unmatched escalations"
        )
        st.dataframe(filtered, use_container_width=True, hide_index=True)
        download_csv(filtered, "Unmatched_Escalations.csv")

    with tabs[3]:
        section_header("Revised reference validation")
        st.dataframe(revised_references, use_container_width=True, hide_index=True)
        download_csv(revised_references, "Revised_References.csv")

    with tabs[4]:
        filtered = searchable_filter(
            support,
            ["Ticket ID", "Agent", "Route", "Normalized_Refund_ID"],
            "Search Support records"
        )
        st.dataframe(filtered, use_container_width=True, hide_index=True)
        download_csv(filtered, "Support_Records.csv")

    with tabs[5]:
        filtered = searchable_filter(
            finance,
            ["Ref No", "Agent Name", "Sector", "Normalized_Refund_ID"],
            "Search Finance records"
        )
        st.dataframe(filtered, use_container_width=True, hide_index=True)
        download_csv(filtered, "Finance_Records.csv")

    st.markdown("### Download Reconciliation Workbook")

    download_excel(
        {
            "Summary": reconciliation,
            "Support Only": support_only,
            "Finance Only": finance_only,
            "Unmatched Escalations": unmatched_escalations,
            "Revised References": revised_references
        },
        "BharatTrip_Reconciliation_Report.xlsx"
    )


# =========================================================
# EXCEPTION INTELLIGENCE
# =========================================================

elif page == "Exception Intelligence":

    section_header(
        "Exception Intelligence",
        "Identify, filter and investigate refund processing exceptions."
    )

    if not exceptions.empty:

        left, right = st.columns([2, 1])

        with left:
            exception_types = sorted(
                exceptions["Exception_Type"]
                .dropna().astype(str).unique()
            )

            selected_types = st.multiselect(
                "Exception categories",
                exception_types,
                default=exception_types
            )

        with right:
            search = st.text_input(
                "Search Refund ID",
                placeholder="e.g. RF-1202"
            )

        filtered = exceptions[
            exceptions["Exception_Type"].astype(str).isin(selected_types)
        ]

        if search:
            filtered = filtered[
                filtered["Refund_ID"].astype(str).str.contains(
                    search, case=False, na=False
                )
            ]


        # Prepare unique refund records
        if "Refund_ID" in filtered.columns:
            unique_refund_records = (
                filtered[
                    filtered["Refund_ID"].notna()
                    & (filtered["Refund_ID"].astype(str).str.strip() != "")
                ]
                .drop_duplicates(subset=["Refund_ID"])
                .copy()
            )
        else:
            unique_refund_records = pd.DataFrame()




        

        # ============================================
        # BHARATTRIP PROFESSIONAL EXCEPTION KPI CARDS
        # ============================================

        unique_count = (
            filtered["Refund_ID"].nunique()
            if "Refund_ID" in filtered.columns else 0
        )

        card1, card2 = st.columns(2, gap="medium")

        # FILTERED EXCEPTIONS
        with card1:

            with st.container(key="exception_kpi_card_all"):

                st.html(f"""
                <div style="
                    font-family:Arial,sans-serif;
                    padding:2px 0 12px 0;
                ">
                    <div style="
                        width:40px;
                        height:40px;
                        background:#FFFFFF;
                        border-radius:11px;
                        display:flex;
                        justify-content:center;
                        align-items:center;
                        margin-bottom:12px;
                    ">
                        <span style="font-size:25px;font-weight:800;color:#3B5288;line-height:1;">▤</span>
                    </div>

                    <div style="
                        color:#596579;
                        font-size:14px;
                        font-weight:750;
                        letter-spacing:.3px;
                    ">FILTERED EXCEPTIONS</div>

                    <div style="
                        color:#263B66;
                        font-size:32px;
                        font-weight:800;
                        margin-top:7px;
                        line-height:1.2;
                    ">{len(filtered):,}</div>

                    <div style="
                        color:#687386;
                        font-size:12px;
                        margin-top:6px;
                    ">All matching exception records</div>
                </div>
                """)

                if st.button(
                    "Explore matching records  →",
                    key="exception_kpi_all",
                    width="stretch"
                ):
                    st.session_state[
                        "exception_kpi_drilldown"
                    ] = "all"

        # UNIQUE REFUND IDS
        with card2:

            with st.container(key="exception_kpi_card_unique"):

                st.html(f"""
                <div style="
                    font-family:Arial,sans-serif;
                    padding:2px 0 12px 0;
                ">
                    <div style="
                        width:40px;
                        height:40px;
                        background:#FFFFFF;
                        border-radius:11px;
                        display:flex;
                        justify-content:center;
                        align-items:center;
                        margin-bottom:12px;
                    ">
                        <!-- Fingerprint icon -->
                        <span style="font-size:27px;font-weight:700;color:#D99A00;line-height:1;">◎</span>
                    </div>

                    <div style="
                        color:#596579;
                        font-size:14px;
                        font-weight:750;
                        letter-spacing:.3px;
                    ">UNIQUE REFUND IDs</div>

                    <div style="
                        color:#263B66;
                        font-size:32px;
                        font-weight:800;
                        margin-top:7px;
                        line-height:1.2;
                    ">{unique_count:,}</div>

                    <div style="
                        color:#687386;
                        font-size:12px;
                        margin-top:6px;
                    ">Distinct refund references</div>
                </div>
                """)

                if st.button(
                    "Explore unique refunds  →",
                    key="exception_kpi_unique",
                    width="stretch"
                ):
                    st.session_state[
                        "exception_kpi_drilldown"
                    ] = "unique"

# KPI drill-down explorer
        drilldown = st.session_state.get(
            "exception_kpi_drilldown"
        )

        if drilldown == "all":
            drill_title = "All Filtered Exception Records"
            drill_data = filtered.copy()

        elif drilldown == "unique":
            drill_title = "Unique Refund ID Explorer"
            drill_data = unique_refund_records.copy()

        else:
            drill_title = None
            drill_data = pd.DataFrame()

        if drill_title is not None:

            st.markdown("---")

            with st.container(border=True):
                st.markdown(f"### {drill_title}")

                query = st.text_input(
                    "Search selected records",
                    key="exception_kpi_search",
                    placeholder="Search Refund ID, exception type or source..."
                )

                if query:
                    mask = drill_data.astype(str).apply(
                        lambda col: col.str.contains(
                            query,
                            case=False,
                            na=False,
                            regex=False
                        )
                    ).any(axis=1)

                    display_data = drill_data[mask].copy()
                else:
                    display_data = drill_data.copy()

                st.caption(
                    f"Showing {len(display_data):,} of "
                    f"{len(drill_data):,} records"
                )

                event = st.dataframe(
                    display_data,
                    width="stretch",
                    hide_index=True,
                    key="exception_kpi_drill_table",
                    on_select="rerun",
                    selection_mode="multi-row"
                )

                selected_rows = list(event.selection.rows)

                if selected_rows:
                    selected_records = display_data.iloc[
                        selected_rows
                    ].copy()

                    st.markdown(
                        f"#### Selected record details "
                        f"({len(selected_records)} selected)"
                    )

                    st.dataframe(
                        selected_records,
                        width="stretch",
                        hide_index=True
                    )

                download_csv(
                    display_data,
                    "BharatTrip_Exception_Drilldown.csv"
                )

                if st.button(
                    "Close record explorer",
                    key="close_exception_kpi_drilldown"
                ):
                    st.session_state.pop(
                        "exception_kpi_drilldown", None
                    )
                    st.session_state.pop(
                        "exception_kpi_search", None
                    )
                    st.rerun()

        else:
            st.info(
                "Select an action below either KPI to explore its records."
            )


        st.markdown("### Exception Category Analysis")

        if not exception_summary.empty:
            fig = px.bar(
                exception_summary,
                x="Exception_Type",
                y="Unique_Refund_IDs",
                color="Unique_Refund_IDs",
                color_continuous_scale=["#B7D5E8", "#244B78"],
                title="Unique Refund IDs by Exception"
            )

            fig.update_layout(xaxis_tickangle=-35)
            st.plotly_chart(styled_chart(fig), use_container_width=True)

    st.warning(
        "Exception records may overlap across refund IDs. "
        "An exception is a review flag, not proof of financial loss."
    )


# =========================================================
# ESCALATION CONTROL TOWER
# =========================================================

elif page == "Escalation Control Tower":

    section_header(
        "Escalation Control Tower",
        "Monitor open cases, ageing and escalation priorities."
    )

    if not escalations.empty:

        status_values = sorted(
            escalations["Escalation_Status"]
            .dropna().astype(str).unique()
        )

        priority_values = sorted(
            escalations["Priority"]
            .dropna().astype(str).unique()
        )

        c1, c2, c3 = st.columns(3)

        with c1:
            selected_status = st.multiselect(
                "Status",
                status_values,
                default=status_values
            )

        with c2:
            selected_priority = st.multiselect(
                "Priority",
                priority_values,
                default=priority_values
            )

        with c3:
            search = st.text_input(
                "Search escalation",
                placeholder="ID, agent or complaint"
            )

        filtered = escalations[
            escalations["Escalation_Status"].astype(str).isin(selected_status)
            & escalations["Priority"].astype(str).isin(selected_priority)
        ].copy()

        if search:
            columns = [
                c for c in [
                    "Escalation ID",
                    "Normalized_Refund_ID",
                    "Agent / Team",
                    "Complaint"
                ] if c in filtered.columns
            ]

            if columns:
                mask = filtered[columns].astype(str).apply(
                    lambda x: x.str.contains(
                        search, case=False, na=False
                    )
                ).any(axis=1)

                filtered = filtered[mask]


        st.markdown("### Escalation Overview")

        # Calculate existing KPI values
        open_mask = (
            filtered["Escalation_Status"].astype(str).str.lower()
            == "open"
        )
        open_records = filtered[open_mask].copy()

        age_records = filtered.copy()
        age_records["_Numeric_Age"] = pd.to_numeric(
            age_records["Escalation_Age_Days"],
            errors="coerce"
        )

        average_age = age_records["_Numeric_Age"].mean()
        average_age_value = (
            f"{average_age:.1f} days"
            if pd.notna(average_age) else "N/A"
        )


        # Professional KPI cards with clear typography and actions

        open_mask = (
            filtered["Escalation_Status"].astype(str).str.lower()
            == "open"
        )
        open_records = filtered[open_mask].copy()

        age_records = filtered.copy()
        age_records["_Numeric_Age"] = pd.to_numeric(
            age_records["Escalation_Age_Days"],
            errors="coerce"
        )

        average_age = age_records["_Numeric_Age"].mean()
        average_age_value = (
            f"{average_age:.1f} days"
            if pd.notna(average_age) else "N/A"
        )

        kpi_cards = [
            {
                "title": "FILTERED CASES",
                "value": f"{len(filtered):,}",
                "note": "All matching escalation records",
                "icon": "▤",
                "color": "#3B5288",
                "background": "#EEF3FF",
                "key": "all",
                "button": "Explore all cases"
            },
            {
                "title": "OPEN CASES",
                "value": f"{len(open_records):,}",
                "note": "Cases requiring follow-up",
                "icon": "!",
                "color": "#C45B65",
                "background": "#FCEEEF",
                "key": "open",
                "button": "Investigate open cases"
            },
            {
                "title": "AVERAGE AGE",
                "value": average_age_value,
                "note": "Average escalation age",
                "icon": "◷",
                "color": "#D99A00",
                "background": "#FFF7E5",
                "key": "age",
                "button": "Review ageing cases"
            }
        ]

        card_columns = st.columns(3)

        for col, item in zip(card_columns, kpi_cards):

            with col:

                st.html(f"""
                <div style="
                    background:{item['background']};
                    border:1px solid #DFE5EF;
                    border-radius:15px;
                    padding:19px 20px;
                    min-height:148px;
                    box-shadow:0 3px 12px rgba(38,59,102,.06);
                    font-family:Arial,sans-serif;
                    box-sizing:border-box;
                ">
                    <div style="
                        display:flex;
                        align-items:center;
                        justify-content:center;
                        width:39px;
                        height:39px;
                        background:#FFFFFF;
                        border-radius:11px;
                        color:{item['color']};
                        font-size:23px;
                        font-weight:800;
                        margin-bottom:12px;
                    ">{item['icon']}</div>

                    <div style="
                        color:#596579;
                        font-size:13px;
                        font-weight:700;
                        letter-spacing:.35px;
                    ">{item['title']}</div>

                    <div style="
                        color:#263B66;
                        font-size:32px;
                        font-weight:800;
                        line-height:1.2;
                        margin-top:6px;
                    ">{item['value']}</div>

                    <div style="
                        color:#687386;
                        font-size:12px;
                        margin-top:7px;
                    ">{item['note']}</div>
                </div>
                """)

                if st.button(
                    item["button"] + "  →",
                    key=f"escalation_kpi_{item['key']}",
                    width="stretch"
                ):
                    st.session_state["escalation_kpi_drilldown"] = item["key"]

        # KPI record explorer
        drilldown = st.session_state.get(
            "escalation_kpi_drilldown"
        )

        drill_options = {
            "all": ("All Filtered Escalations", filtered.copy()),
            "open": ("Open Escalations", open_records.copy()),
            "age": (
                "Ageing Case Explorer",
                age_records.dropna(subset=["_Numeric_Age"])
                .sort_values("_Numeric_Age", ascending=False)
                .drop(columns=["_Numeric_Age"])
            )
        }

        if drilldown in drill_options:

            drill_title, drill_data = drill_options[drilldown]

            st.markdown("---")

            with st.container(border=True):
                st.markdown(f"### {drill_title}")

                search_query = st.text_input(
                    "Search escalation records",
                    placeholder="Search ID, refund reference, agent or complaint...",
                    key="escalation_kpi_drill_search"
                )

                if search_query:
                    mask = drill_data.astype(str).apply(
                        lambda col: col.str.contains(
                            search_query,
                            case=False,
                            na=False,
                            regex=False
                        )
                    ).any(axis=1)

                    displayed_records = drill_data[mask].copy()
                else:
                    displayed_records = drill_data.copy()

                st.caption(
                    f"Showing {len(displayed_records):,} "
                    f"of {len(drill_data):,} records"
                )

                event = st.dataframe(
                    displayed_records,
                    width="stretch",
                    hide_index=True,
                    key="escalation_kpi_drill_table",
                    on_select="rerun",
                    selection_mode="multi-row"
                )


                if event.selection.rows:
                    selected_records = displayed_records.iloc[
                        event.selection.rows
                    ].copy()

                    st.markdown(
                        f"#### Selected escalation records ({len(selected_records)})"
                    )

                    st.dataframe(
                        selected_records,
                        width="stretch",
                        hide_index=True
                    )

                    # Preserve the existing detailed case panel
                    selected_record = selected_records.iloc[0]
                    record = selected_record.to_dict()

                    def selected_value(*fields, default="Not available"):
                        for field in fields:
                            value = record.get(field)
                            if value is not None and not pd.isna(value):
                                return str(value)
                        return default

                    import html as html_module

                    case_id = selected_value("Escalation ID")
                    refund_id = selected_value(
                        "Normalized_Refund_ID", "Refund_ID"
                    )
                    status = selected_value(
                        "Escalation_Status", "Status"
                    )
                    priority = selected_value("Priority")
                    age = selected_value(
                        "Escalation_Age_Days", "Days Open"
                    )
                    agent = selected_value("Agent / Team")
                    channel = selected_value("Channel")
                    complaint = selected_value("Complaint")

                    status_color = (
                        "#C45B65" if status.upper() == "OPEN"
                        else "#26966F" if status.upper() == "RESOLVED"
                        else "#3B5288"
                    )

                    priority_color = (
                        "#C45B65" if priority.upper() == "HIGH"
                        else "#D99A00" if priority.upper() == "MEDIUM"
                        else "#3B5288"
                    )

                    st.markdown("---")
                    st.markdown("### Selected Case Investigation")

                    st.html(f"""
                    <div style="
                        background:#3B5288;
                        padding:20px;
                        border-radius:14px;
                        margin-bottom:15px;
                    ">
                        <div style="color:#FFB21A;font-size:12px;
                                    font-weight:700;">
                            BHARATTRIP · CASE DETAILS
                        </div>
                        <div style="color:#FFFFFF;font-size:25px;
                                    font-weight:750;margin-top:8px;">
                            {html_module.escape(case_id)}
                        </div>
                        <div style="color:#E8EEFA;font-size:13px;
                                    margin-top:5px;">
                            Refund Reference: {html_module.escape(refund_id)}
                        </div>
                    </div>
                    """)

                    detail_cols = st.columns(4)

                    details = [
                        ("STATUS", status, status_color, "#FCEEEF"),
                        ("PRIORITY", priority, priority_color, "#FFF7E5"),
                        ("DAYS OPEN", age, "#3B5288", "#EEF3FF"),
                        ("CHANNEL", channel, "#3B5288", "#EEF3FF")
                    ]

                    for col, (label, value, accent, bg) in zip(
                        detail_cols, details
                    ):
                        with col:
                            st.html(f"""
                            <div style="
                                background:{bg};
                                padding:15px;
                                min-height:95px;
                                border-radius:11px;
                                border:1px solid #E1E7F0;
                            ">
                                <div style="font-size:11px;
                                            color:#687386;
                                            font-weight:700;">
                                    {html_module.escape(label)}
                                </div>
                                <div style="font-size:18px;
                                            color:{accent};
                                            font-weight:750;
                                            margin-top:10px;
                                            overflow-wrap:anywhere;">
                                    {html_module.escape(value)}
                                </div>
                            </div>
                            """)

                    st.markdown("#### Complaint Details")
                    st.info(complaint)

                    st.markdown("#### Agent / Team")
                    st.write(agent)

                    with st.expander("View complete case record"):
                        st.dataframe(
                            pd.DataFrame([record]),
                            width="stretch",
                            hide_index=True
                        )

                    st.warning(
                        "Human review is required. Case information does not "
                        "confirm payment or authorise a refund."
                    )

                download_csv(
                    displayed_records,
                    "BharatTrip_Escalation_KPI_Drilldown.csv"
                )

                if st.button(
                    "Close record explorer",
                    key="close_escalation_kpi_explorer"
                ):
                    st.session_state.pop(
                        "escalation_kpi_drilldown", None
                    )
                    st.session_state.pop(
                        "escalation_kpi_drill_search", None
                    )
                    st.rerun()

        if "Priority" in filtered.columns:
            priority_data = (
                filtered["Priority"]
                .value_counts()
                .rename_axis("Priority")
                .reset_index(name="Cases")
            )

            fig = px.bar(
                priority_data,
                x="Priority",
                y="Cases",
                color="Priority",
                title="Filtered Priority Distribution",
                color_discrete_sequence=[
                    "#244B78", "#20A69A", "#E7B65C", "#A8B4C7"
                ]
            )

            st.plotly_chart(styled_chart(fig), use_container_width=True)

        st.markdown("### Escalation Register")

        st.dataframe(
            filtered,
            use_container_width=True,
            hide_index=True
        )

        download_csv(
            filtered,
            "BharatTrip_Escalation_Register.csv"
        )


        st.markdown("### Case Investigation")

        if not filtered.empty and "Escalation ID" in filtered.columns:

            selected_id = st.selectbox(
                "Select an escalation to investigate",
                filtered["Escalation ID"].astype(str).tolist(),
                key="case_investigation_selector"
            )

            case = filtered[
                filtered["Escalation ID"].astype(str) == selected_id
            ]

            if not case.empty:

                record = case.iloc[0].to_dict()

                def case_value(field, default="Not available"):
                    value = record.get(field, default)
                    if pd.isna(value):
                        return default
                    return str(value)

                status = case_value("Escalation_Status",
                                    case_value("Status", "Unknown"))
                priority = case_value("Priority", "Unclassified")

                status_upper = status.upper()
                priority_upper = priority.upper()

                status_color = (
                    "#C45B65" if status_upper == "OPEN"
                    else "#26966F" if status_upper == "RESOLVED"
                    else "#D99A00"
                )

                priority_color = (
                    "#C45B65" if priority_upper == "HIGH"
                    else "#D99A00" if priority_upper == "MEDIUM"
                    else "#3B5288"
                )

                st.html(f"""
                <div style="
                    background:#FFFFFF;
                    border:1px solid #E2E7F0;
                    border-radius:14px;
                    padding:20px;
                    box-shadow:0 3px 12px rgba(38,59,102,0.06);
                    margin:10px 0 18px 0;
                ">
                    <div style="
                        color:#263B66;
                        font-size:21px;
                        font-weight:750;
                    ">Investigation Summary</div>

                    <div style="
                        color:#687386;
                        font-size:13px;
                        margin-top:5px;
                    ">Escalation reference: {html.escape(selected_id)}</div>

                    <div style="
                        display:flex;
                        gap:10px;
                        margin-top:15px;
                        flex-wrap:wrap;
                    ">
                        <span style="
                            background:#FCEEEF;
                            color:{status_color};
                            padding:7px 13px;
                            border-radius:20px;
                            font-size:12px;
                            font-weight:700;
                        ">STATUS: {html.escape(status.upper())}</span>

                        <span style="
                            background:#FFF7E5;
                            color:{priority_color};
                            padding:7px 13px;
                            border-radius:20px;
                            font-size:12px;
                            font-weight:700;
                        ">PRIORITY: {html.escape(priority.upper())}</span>
                    </div>
                </div>
                """)

                # ==========================================
                # BHARATTRIP - INTERACTIVE INVESTIGATION KPIs
                # ==========================================

                metric_specs = [
                    {
                        "id": "refund",
                        "title": "REFUND REFERENCE",
                        "field": "Normalized_Refund_ID",
                        "value": case_value("Normalized_Refund_ID"),
                        "icon": "ID",
                        "description": "Cases sharing this refund reference",
                        "action": "Explore refund cases",
                        "explorer": "Cases With the Same Refund Reference",
                        "background": "#EEF3FF",
                        "accent": "#3B5288"
                    },
                    {
                        "id": "age",
                        "title": "DAYS OPEN",
                        "field": "Escalation_Age_Days",
                        "value": case_value("Escalation_Age_Days"),
                        "icon": "◷",
                        "description": "Cases with the same age in days",
                        "action": "Explore same-age cases",
                        "explorer": "Cases With the Same Age",
                        "background": "#FFF7E5",
                        "accent": "#A66B00"
                    },
                    {
                        "id": "agent",
                        "title": "AGENT / TEAM",
                        "field": "Agent / Team",
                        "value": case_value("Agent / Team"),
                        "icon": "@",
                        "description": "Cases assigned to this agent or team",
                        "action": "Explore team cases",
                        "explorer": "Cases Assigned to the Same Agent / Team",
                        "background": "#F1F4F8",
                        "accent": "#52657C"
                    },
                    {
                        "id": "channel",
                        "title": "CHANNEL",
                        "field": "Channel",
                        "value": case_value("Channel"),
                        "icon": "↔",
                        "description": "Cases received through this channel",
                        "action": "Explore channel cases",
                        "explorer": "Cases Received Through the Same Channel",
                        "background": "#EEF1FB",
                        "accent": "#4F5D95"
                    }
                ]

                metric_cols = st.columns(4, gap="small")

                for col, item in zip(metric_cols, metric_specs):

                    with col:

                        with st.container(
                            key=f"investigation_metric_card_{item['id']}"
                        ):

                            st.html(f"""
                            <div class="investigation-metric-content">

                                <div class="investigation-metric-icon"
                                     style="
                                        background:#FFFFFF;
                                        color:{item['accent']};
                                     ">
                                    {html.escape(item['icon'])}
                                </div>

                                <div class="investigation-metric-label">
                                    {html.escape(item['title'])}
                                </div>

                                <div class="investigation-metric-value">
                                    {html.escape(item['value'])}
                                </div>

                                <div class="investigation-metric-note">
                                    {html.escape(item['description'])}
                                </div>

                            </div>
                            """)

                            if st.button(
                                item["action"] + "  →",
                                key=f"investigation_metric_action_{item['id']}",
                                width="stretch"
                            ):
                                st.session_state[
                                    "investigation_metric_drilldown"
                                ] = item["id"]

                # ==========================================
                # RELATED CASE EXPLORER
                # ==========================================

                active_metric = st.session_state.get(
                    "investigation_metric_drilldown"
                )

                active_spec = next(
                    (
                        item for item in metric_specs
                        if item["id"] == active_metric
                    ),
                    None
                )

                if active_spec is not None:

                    st.markdown("---")
                    st.markdown(
                        f"### {active_spec['explorer']}"
                    )

                    target_value = record.get(active_spec["field"])

                    missing_value = (
                        target_value is None
                        or pd.isna(target_value)
                        or str(target_value).strip().lower()
                        in {"", "nan", "none", "nat", "not available"}
                    )

                    if missing_value:

                        st.warning(
                            "The selected case does not contain a valid "
                            "value for this metric, so related cases "
                            "cannot be matched."
                        )

                        related_records = filtered.iloc[0:0].copy()

                    elif active_metric == "age":

                        target_age = pd.to_numeric(
                            pd.Series([target_value]),
                            errors="coerce"
                        ).iloc[0]

                        numeric_ages = pd.to_numeric(
                            filtered["Escalation_Age_Days"],
                            errors="coerce"
                        )

                        related_records = filtered[
                            numeric_ages.eq(target_age)
                        ].copy()

                    else:

                        target_text = str(target_value).strip()

                        matching_values = (
                            filtered[active_spec["field"]]
                            .fillna("")
                            .astype(str)
                            .str.strip()
                            .str.casefold()
                        )

                        related_records = filtered[
                            matching_values.eq(target_text.casefold())
                        ].copy()

                    st.caption(
                        f"{len(related_records):,} cases match "
                        f"{active_spec['title'].lower()}: "
                        f"{active_spec['value']}"
                    )

                    search_key = (
                        f"investigation_metric_search_{active_metric}"
                    )

                    related_query = st.text_input(
                        "Search related cases",
                        key=search_key,
                        placeholder=(
                            "Search escalation ID, refund reference, "
                            "agent or complaint..."
                        )
                    )

                    if related_query:

                        related_mask = related_records.astype(str).apply(
                            lambda column: column.str.contains(
                                related_query,
                                case=False,
                                na=False,
                                regex=False
                            )
                        ).any(axis=1)

                        displayed_related = related_records[
                            related_mask
                        ].copy()

                    else:

                        displayed_related = related_records.copy()

                    st.caption(
                        f"Showing {len(displayed_related):,} of "
                        f"{len(related_records):,} matching records"
                    )

                    related_event = st.dataframe(
                        displayed_related,
                        width="stretch",
                        hide_index=True,
                        key=f"investigation_metric_table_{active_metric}",
                        on_select="rerun",
                        selection_mode="multi-row"
                    )

                    if related_event.selection.rows:

                        selected_related = displayed_related.iloc[
                            list(related_event.selection.rows)
                        ].copy()

                        st.markdown(
                            f"#### Selected related cases "
                            f"({len(selected_related)})"
                        )

                        st.dataframe(
                            selected_related,
                            width="stretch",
                            hide_index=True
                        )

                    download_csv(
                        displayed_related,
                        f"BharatTrip_Related_{active_metric.title()}_Cases.csv"
                    )

                    if st.button(
                        "Close related-case explorer",
                        key="close_related_case_explorer"
                    ):
                        st.session_state.pop(
                            "investigation_metric_drilldown",
                            None
                        )
                        st.rerun()


                # ==========================================
                                # ==========================================
                # INTERACTIVE COMPLAINT DETAILS
                # ==========================================

                complaint = case_value("Complaint")

                with st.container(border=True):
                    st.markdown("### Complaint Details")
                    st.caption(
                        "Recorded complaint associated with this escalation."
                    )

                    with st.expander(
                        "View complaint description",
                        expanded=True
                    ):
                        st.info(complaint)

                        if st.button(
                            "Copy complaint description",
                            key="copy_investigation_complaint"
                        ):
                            st.code(complaint, language=None)
                            st.success(
                                "Complaint text is displayed in a "
                                "copyable code block."
                            )

                # ==========================================
                # INTERACTIVE INVESTIGATION INFORMATION
                # ==========================================

                st.markdown("### Investigation Information")
                st.caption(
                    "Expand each group to inspect the selected case."
                )

                # Group 1: Case identification
                with st.expander(
                    "01  |  Case Identification",
                    expanded=True
                ):
                    id_col1, id_col2 = st.columns(2)

                    escalation_id = case_value("Escalation ID")
                    refund_reference = case_value(
                        "Normalized_Refund_ID",
                        case_value("Related Ticket / Ref")
                    )
                    ticket_reference = case_value(
                        "Related Ticket / Ref"
                    )

                    with id_col1:
                        st.markdown("**Escalation ID**")
                        st.code(escalation_id, language=None)

                    with id_col2:
                        st.markdown("**Refund Reference**")
                        st.code(refund_reference, language=None)

                    st.markdown("**Related Ticket / Reference**")
                    st.write(ticket_reference)

                # Group 2: Case ownership and intake
                with st.expander(
                    "02  |  Ownership & Communication",
                    expanded=False
                ):
                    owner_col1, owner_col2 = st.columns(2)

                    with owner_col1:
                        st.markdown("**Agent / Team**")
                        st.write(case_value("Agent / Team"))

                        st.markdown("**Raised By**")
                        st.write(case_value("Raised By"))

                    with owner_col2:
                        st.markdown("**Channel**")
                        st.write(case_value("Channel"))

                        st.markdown("**Raised On**")
                        st.write(case_value("Raised On"))

                # Group 3: Status and validation
                with st.expander(
                    "03  |  Status & Validation",
                    expanded=False
                ):
                    status_col1, status_col2 = st.columns(2)

                    current_status = case_value(
                        "Escalation_Status",
                        case_value("Status")
                    )

                    priority = case_value("Priority")
                    resolved_on = case_value("Resolved On")
                    validation = case_value("Reference_Validation")
                    candidate_ref = case_value("Candidate_Refund_ID")
                    days_open = case_value(
                        "Escalation_Age_Days",
                        case_value("Days Open")
                    )

                    with status_col1:
                        st.markdown("**Escalation Status**")

                        if current_status.upper() == "RESOLVED":
                            st.success(current_status)
                        elif current_status.upper() == "OPEN":
                            st.warning(current_status)
                        else:
                            st.info(current_status)

                        st.markdown("**Priority**")
                        st.write(priority)

                        st.markdown("**Days Open**")
                        st.write(days_open)

                    with status_col2:
                        st.markdown("**Resolved On**")
                        st.write(resolved_on)

                        st.markdown("**Reference Validation**")

                        if "valid" in validation.lower():
                            st.success(validation)
                        else:
                            st.warning(validation)

                        st.markdown("**Candidate Refund ID**")
                        st.write(candidate_ref)

                # ==========================================
                # COMPLETE ORIGINAL CASE RECORD
                # ==========================================

                with st.expander(
                    "View complete case record",
                    expanded=False
                ):
                    full_record = pd.DataFrame([record])

                    st.caption(
                        "All original fields available for this escalation."
                    )

                    st.dataframe(
                        full_record,
                        width="stretch",
                        hide_index=True
                    )

                    download_csv(
                        full_record,
                        f"BharatTrip_{case_value('Escalation ID')}_Complete_Case.csv"
                    )

                st.warning(
                    "Human investigation is required. This information "
                    "does not confirm payment or authorize a refund."
                )


# AI CASE REVIEW
# =========================================================

elif page == "AI Case Review":

    section_header(
        "AI-Assisted Case Review",
        "Review complaint categories, responsible teams and recommended actions."
    )

    st.info(
        "Classification is based on transparent keyword rules. "
        "Recommendations support human investigation and do not "
        "approve refunds or confirm payments."
    )

    if not case_reviews.empty:

        categories = sorted(
            case_reviews["AI_Issue_Category"]
            .dropna().astype(str).unique()
        )

        selected_categories = st.multiselect(
            "Filter by issue category",
            categories,
            default=categories
        )

        filtered = case_reviews[
            case_reviews["AI_Issue_Category"].astype(str)
            .isin(selected_categories)
        ].copy()

        # ============================================
        # BHARATTRIP AI CASE REVIEW - PROFESSIONAL KPIs
        # ============================================

        avg_age = pd.to_numeric(
            filtered["Escalation_Age_Days"],
            errors="coerce"
        ).mean()

        c1, c2, c3 = st.columns(3, gap="medium")

        with c1:
            with st.container(key="ai_case_kpi_reviewed"):
                st.markdown(
                    f"""
                    <div class="ai-case-kpi-content">
                        <div class="ai-case-kpi-icon reviewed-icon">✓</div>
                        <div class="ai-case-kpi-label">CASES REVIEWED</div>
                        <div class="ai-case-kpi-value">{len(filtered):,}</div>
                        <div class="ai-case-kpi-note">
                            Cases in the current category filter
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        with c2:
            with st.container(key="ai_case_kpi_categories"):
                st.markdown(
                    f"""
                    <div class="ai-case-kpi-content">
                        <div class="ai-case-kpi-icon category-icon">▦</div>
                        <div class="ai-case-kpi-label">ISSUE CATEGORIES</div>
                        <div class="ai-case-kpi-value">
                            {filtered["AI_Issue_Category"].nunique():,}
                        </div>
                        <div class="ai-case-kpi-note">
                            Distinct issue types in filtered cases
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        with c3:
            with st.container(key="ai_case_kpi_age"):
                st.markdown(
                    f"""
                    <div class="ai-case-kpi-content">
                        <div class="ai-case-kpi-icon age-icon">◷</div>
                        <div class="ai-case-kpi-label">AVERAGE CASE AGE</div>
                        <div class="ai-case-kpi-value">
                            {f"{avg_age:.1f} days" if pd.notna(avg_age) else "N/A"}
                        </div>
                        <div class="ai-case-kpi-note">
                            Mean escalation age across filtered cases
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )


        chart_col, table_col = st.columns([1, 1])

        with chart_col:
            if not ai_summary.empty:
                fig = px.bar(
                    ai_summary,
                    x="Total_Cases",
                    y="AI_Issue_Category",
                    orientation="h",
                    title="AI Issue Category Distribution",
                    color="Total_Cases",
                    color_continuous_scale=["#B7D5E8", "#244B78"]
                )

                fig.update_layout(
                    yaxis={"categoryorder": "total ascending"}
                )

                st.plotly_chart(
                    styled_chart(fig),
                    use_container_width=True
                )

        with table_col:
            if not ai_summary.empty:
                st.markdown("### Category Summary")

                st.dataframe(
                    ai_summary,
                    use_container_width=True,
                    hide_index=True
                )

        st.markdown("### Case-level Review")

        st.dataframe(
            filtered,
            use_container_width=True,
            hide_index=True
        )


        st.markdown("---")
        st.markdown("### Individual Case Investigation")
        st.caption(
            "Select a case to inspect its AI classification and recommended action."
        )

        if "Escalation ID" in filtered.columns and not filtered.empty:

            case_options = filtered["Escalation ID"].astype(str).tolist()

            selected_case_id = st.selectbox(
                "Choose an escalation case",
                case_options,
                key="ai_individual_case_selector"
            )

            selected_case = filtered[
                filtered["Escalation ID"].astype(str)
                == selected_case_id
            ].iloc[0]

            def ai_case_value(field, default="Not available"):
                value = selected_case.get(field, default)
                if pd.isna(value):
                    return default
                return str(value)

            refund_id = ai_case_value("Normalized_Refund_ID")
            category = ai_case_value("AI_Issue_Category")
            team = ai_case_value("Responsible_Team")
            recommendation = ai_case_value("Recommended_Next_Action")
            complaint = ai_case_value("Complaint")
            age = ai_case_value("Escalation_Age_Days")
            priority = ai_case_value("Priority", "Requires review")

            safe_id = html.escape(selected_case_id)
            safe_refund = html.escape(refund_id)
            safe_category = html.escape(category)
            safe_team = html.escape(team)
            safe_recommendation = html.escape(recommendation)
            safe_complaint = html.escape(complaint)

            # Professional case header
            st.html(f"""
            <div style="
                background:#3B5288;
                border-radius:16px;
                padding:23px;
                margin:12px 0 16px 0;
                box-shadow:0 5px 16px rgba(38,59,102,0.12);
            ">
                <div style="
                    color:#FFCA54;
                    font-size:12px;
                    font-weight:700;
                    letter-spacing:1px;
                ">BHARATTRIP · AI CASE INVESTIGATION</div>

                <div style="
                    color:#FFFFFF;
                    font-size:27px;
                    font-weight:750;
                    margin-top:9px;
                ">{safe_id}</div>

                <div style="
                    color:#E8EEFA;
                    font-size:14px;
                    margin-top:5px;
                ">Refund Reference: {safe_refund}</div>
            </div>
            """)

            # Classification badges
            st.html(f"""
            <div style="
                display:flex;
                gap:10px;
                flex-wrap:wrap;
                margin-bottom:17px;
            ">
                <span style="
                    background:#EEF3FF;
                    color:#3B5288;
                    padding:9px 14px;
                    border-radius:9px;
                    font-size:13px;
                    font-weight:650;
                ">ISSUE: {safe_category}</span>

                <span style="
                    background:#FFF3D7;
                    color:#805900;
                    padding:9px 14px;
                    border-radius:9px;
                    font-size:13px;
                    font-weight:650;
                ">TEAM: {safe_team}</span>
            </div>
            """)

            # Information cards
            information_cards = [
                ("Refund Reference", refund_id, "#EEF3FF", "#3B5288"),
                ("Case Age", str(age) + " days" if age != "Not available" else age,
                 "#FFF7E5", "#805900"),
                ("Responsible Team", team, "#EEF3FF", "#3B5288"),
                ("Priority", priority, "#FCEEEF", "#A34450")
            ]

            card_columns = st.columns(4)

            for col, (label, value, bg, accent) in zip(
                card_columns, information_cards
            ):
                with col:
                    st.html(f"""
                    <div style="
                        background:{bg};
                        border:1px solid #E2E7F0;
                        border-radius:13px;
                        padding:15px;
                        min-height:112px;
                        box-shadow:0 3px 10px rgba(38,59,102,0.04);
                    ">
                        <div style="
                            color:#687386;
                            font-size:12px;
                            font-weight:600;
                        ">{html.escape(label)}</div>

                        <div style="
                            color:{accent};
                            font-size:17px;
                            font-weight:750;
                            margin-top:12px;
                            overflow-wrap:anywhere;
                        ">{html.escape(value)}</div>
                    </div>
                    """)

            # ==========================================
            # ==========================================
            # INTERACTIVE CUSTOMER / AGENT COMPLAINT
            # ==========================================

            with st.expander(
                "Customer / Agent Complaint",
                expanded=False
            ):
                st.caption("Review the original customer or agent complaint.")

                st.info(complaint)

                if st.button(
                    "Show copyable complaint text",
                    key="ai_review_copy_complaint"
                ):
                    st.code(complaint, language=None)

            # ==========================================
            # INTERACTIVE AI RECOMMENDED NEXT ACTION
            # ==========================================

            with st.expander(
                "AI Recommended Next Action",
                expanded=False
            ):
                st.caption("Review the suggested operational response.")

                st.markdown("**SUGGESTED OPERATIONAL ACTION**")
                st.warning(recommendation)

                st.caption(
                    "This is a recommendation for human review, "
                    "not an automatic refund approval."
                )

                if st.button(
                    "Show copyable recommendation",
                    key="ai_review_copy_recommendation"
                ):
                    st.code(recommendation, language=None)


            # Professional Case Information and Action Panel
            case_record = pd.DataFrame([selected_case.to_dict()])

            view_state_key = f"bharattrip_view_{selected_case_id}"

            with st.container(border=True):

                st.markdown("### Case Information")
                st.caption(
                    "Expand each section to inspect the selected case."
                )

                with st.expander(
                    "01 | Case Identification",
                    expanded=True
                ):
                    id_col1, id_col2 = st.columns(2)

                    with id_col1:
                        st.markdown("**Escalation ID**")
                        st.code(selected_case_id, language=None)

                    with id_col2:
                        st.markdown("**Refund Reference**")
                        st.code(refund_id, language=None)

                with st.expander(
                    "02 | AI Classification & Ownership",
                    expanded=False
                ):
                    class_col1, class_col2 = st.columns(2)

                    with class_col1:
                        st.markdown("**Issue Category**")
                        st.write(category)

                        st.markdown("**Responsible Team**")
                        st.write(team)

                    with class_col2:
                        st.markdown("**Priority**")
                        st.write(priority)

                        st.markdown("**Case Age**")
                        st.write(
                            f"{age} days"
                            if age != "Not available"
                            else age
                        )

                with st.expander(
                    "03 | Complaint & Recommended Action",
                    expanded=False
                ):
                    st.markdown("**Customer / Agent Complaint**")
                    st.info(complaint)

                    st.markdown("**AI Recommended Next Action**")
                    st.warning(recommendation)

                with st.expander(
                    "04 | Complete Original Case Record",
                    expanded=False
                ):
                    st.caption(
                        "All original fields available for this case."
                    )
                    st.dataframe(
                        case_record,
                        width="stretch",
                        hide_index=True
                    )

                view_col, export_col = st.columns(2)

                with view_col:
                    if st.button(
                        "View case",
                        key="bharattrip_view_case_button",
                        type="primary",
                        width="stretch"
                    ):
                        st.session_state[view_state_key] = not (
                            st.session_state.get(view_state_key, False)
                        )

                with export_col:
                    excel_buffer = io.BytesIO()

                    with pd.ExcelWriter(
                        excel_buffer, engine="openpyxl"
                    ) as writer:
                        case_record.to_excel(
                            writer,
                            sheet_name="Case Details",
                            index=False
                        )

                    st.download_button(
                        "Export report",
                        data=excel_buffer.getvalue(),
                        file_name=f"BharatTrip_{selected_case_id}_Report.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                        key="bharattrip_export_case_button",
                        width="stretch"
                    )

            if st.session_state.get(view_state_key, False):
                st.markdown("### Complete Case Details")
                st.dataframe(
                    case_record,
                    width="stretch",
                    hide_index=True
                )

            with st.expander("Export all filtered cases"):
                bulk_col1, bulk_col2 = st.columns(2)

                with bulk_col1:
                    st.download_button(
                        "Download filtered CSV",
                        data=filtered.to_csv(index=False).encode("utf-8"),
                        file_name="BharatTrip_AI_Case_Review.csv",
                        mime="text/csv",
                        key="bharattrip_bulk_csv",
                        width="stretch"
                    )

                with bulk_col2:
                    bulk_buffer = io.BytesIO()

                    with pd.ExcelWriter(
                        bulk_buffer, engine="openpyxl"
                    ) as writer:
                        filtered.to_excel(
                            writer,
                            sheet_name="Filtered Cases",
                            index=False
                        )
                        ai_summary.to_excel(
                            writer,
                            sheet_name="Category Summary",
                            index=False
                        )

                    st.download_button(
                        "Download filtered Excel",
                        data=bulk_buffer.getvalue(),
                        file_name="BharatTrip_AI_Case_Review.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                        key="bharattrip_bulk_excel",
                        width="stretch"
                    )

# =========================================================
# GLOBAL FOOTER
# =========================================================

st.markdown("---")

st.markdown(
    '<div class="footer">'
    'BHARATTRIP REFUND INTELLIGENCE PLATFORM · '
    'ASSESSMENT PROTOTYPE · HUMAN REVIEW REQUIRED'
    '</div>',
    unsafe_allow_html=True
)
