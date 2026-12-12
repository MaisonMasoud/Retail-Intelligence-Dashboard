import sqlite3
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


# =========================================================
# 1. CONFIGURATION & THEME
# =========================================================

st.set_page_config(
    page_title="Retail Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

DB_PATH = Path(__file__).with_name("bidm.db")

BURGUNDY = "#492536"
WINE = "#793D50"
DUSTY_PINK = "#C47F91"
BLUSH = "#E7B8BC"
CREAM = "#F8F1ED"
TEXT = "#3C2932"
MUTED = "#8A737B"
WHITE = "#FFFFFF"

CHART_COLORS = [BURGUNDY, WINE, DUSTY_PINK, BLUSH, "#D8C3C7"]


# =========================================================
# 2. CUSTOM CSS
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background-color: #F8F1ED;
    color: #3C2932;
}

[data-testid="stSidebar"] {
    background-color: #492536;
}

/* Sidebar default text */
[data-testid="stSidebar"] {
    background-color: #492536;
}

[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] .stCaption {
    color: #FFFFFF !important;
}

/* Input text */
[data-testid="stSidebar"] input {
    color: #492536 !important;
    -webkit-text-fill-color: #492536 !important;
}

[data-testid="stSidebar"] .stMultiSelect div[data-baseweb="select"] span {
    color: #3C2932 !important;
}

.main-header {
    background: linear-gradient(115deg, #492536 0%, #793D50 100%);
    padding: 28px 32px;
    border-radius: 17px;
    margin-bottom: 22px;
}

.main-header h1 {
    color: white;
    font-size: 31px;
    font-weight: 800;
    margin: 0;
    letter-spacing: -0.6px;
}

.main-header p {
    color: #F4E4E8;
    font-size: 14px;
    margin: 7px 0 0 0;
}

.section-heading {
    color: #492536;
    font-size: 21px;
    font-weight: 800;
    margin-top: 17px;
    margin-bottom: 4px;
}

.section-description {
    color: #8A737B;
    font-size: 12px;
    margin-bottom: 14px;
}

[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #EADDE0;
    border-radius: 13px;
    padding: 17px 18px;
    box-shadow: 0 3px 12px rgba(73,37,54,0.06);
    min-height: 112px;
}

[data-testid="stMetricLabel"] {
    color: #8A737B;
    font-size: 13px;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #492536;
    font-size: 25px;
    font-weight: 800;
}

[data-testid="stPlotlyChart"] {
    background: #FFFFFF;
    border: 1px solid #EADDE0;
    border-radius: 13px;
    padding: 9px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #EADDE0;
    border-radius: 12px;
    overflow: hidden;
}

.stButton button, .stDownloadButton button {
    border-radius: 9px;
    font-weight: 600;
}

hr {
    border-color: #EADDE0;
}

.footer {
    color: #8A737B;
    text-align: center;
    font-size: 12px;
    padding: 15px;
}

/* =====================================
   SIDEBAR FILTERS - BURGUNDY & SAND
===================================== */

/* Date input and filter fields */
[data-testid="stSidebar"] [data-baseweb="input"],
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #F8F1ED !important;
    border: 1px solid #C47F91 !important;
    border-radius: 8px !important;
}

/* Date numbers and input text */
[data-testid="stSidebar"] input,
[data-testid="stSidebar"] [data-baseweb="select"] input {
    color: #492536 !important;
    -webkit-text-fill-color: #492536 !important;
}

/* Selected values inside Store Type, Stores, Departments */
[data-testid="stSidebar"] [data-baseweb="tag"] {
    background-color: #E7B8BC !important;
    border: 1px solid #C47F91 !important;
    border-radius: 6px !important;
}

[data-testid="stSidebar"] [data-baseweb="tag"] span {
    color: #492536 !important;
}

/* Dropdown selected value text */
[data-testid="stSidebar"] [data-baseweb="select"] span {
    color: #492536 !important;
}

/* Dropdown menu */
[data-baseweb="popover"] [role="listbox"] {
    background-color: #F8F1ED !important;
}

[data-baseweb="popover"] [role="option"] {
    background-color: #F8F1ED !important;
    color: #492536 !important;
}

[data-baseweb="popover"] [role="option"]:hover {
    background-color: #E7B8BC !important;
    color: #492536 !important;
}

/* Calendar popup */
[data-baseweb="calendar"] {
    background-color: #F8F1ED !important;
    color: #492536 !important;
}

[data-baseweb="calendar"] * {
    color: #492536 !important;
}

/* Date picker icon */
[data-testid="stSidebar"] button svg {
    fill: #793D50 !important;
    color: #793D50 !important;
}

/* Focus effect */
[data-testid="stSidebar"] [data-baseweb="input"]:focus-within,
[data-testid="stSidebar"] [data-baseweb="select"]:focus-within > div {
    border-color: #793D50 !important;
    box-shadow: 0 0 0 1px #793D50 !important;
}
/* FIX DATE INPUT COLORS */
[data-testid="stSidebar"] [data-testid="stDateInput"] input {
    background-color: #F8F1ED !important;
    color: #492536 !important;
    -webkit-text-fill-color: #492536 !important;
    border: 1px solid #C47F91 !important;
}

[data-testid="stSidebar"] [data-testid="stDateInput"] svg {
    color: #492536 !important;
    fill: #492536 !important;
}

/* FIX WEEK TYPE RADIO BUTTONS */
[data-testid="stSidebar"] [role="radiogroup"] label {
    color: #F8F1ED !important;
}

[data-testid="stSidebar"] [role="radiogroup"] label div {
    color: #F8F1ED !important;
}

/* REMOVE RED SELECTION COLORS */
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #F8F1ED !important;
    border-color: #C47F91 !important;
}

[data-testid="stSidebar"] [data-baseweb="tag"] {
    background-color: #E7B8BC !important;
    border-color: #C47F91 !important;
}

[data-testid="stSidebar"] [data-baseweb="tag"] * {
    color: #492536 !important;
}

/* =====================================
   FINAL SIDEBAR COLOR FIX
===================================== */

/* Date input - force readable text */
[data-testid="stSidebar"] [data-testid="stDateInput"] input,
[data-testid="stSidebar"] [data-testid="stDateInput"] input::placeholder {
    background-color: #F8F1ED !important;
    color: #492536 !important;
    -webkit-text-fill-color: #492536 !important;
    opacity: 1 !important;
    font-weight: 600 !important;
}

/* Date input container */
[data-testid="stSidebar"] [data-testid="stDateInput"] div[data-baseweb="input"] {
    background-color: #F8F1ED !important;
    border: 1px solid #C47F91 !important;
}

/* Week Type select box */
[data-testid="stSidebar"] [data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background-color: #F8F1ED !important;
    border-color: #C47F91 !important;
}

/* Week Type selected text */
[data-testid="stSidebar"] [data-testid="stSelectbox"] div[data-baseweb="select"] span {
    color: #492536 !important;
    -webkit-text-fill-color: #492536 !important;
}

/* Multiselect selected tags */
[data-testid="stSidebar"] [data-baseweb="tag"] {
    background-color: #E7B8BC !important;
    border: 1px solid #C47F91 !important;
}

[data-testid="stSidebar"] [data-baseweb="tag"] span,
[data-testid="stSidebar"] [data-baseweb="tag"] svg {
    color: #492536 !important;
    fill: #492536 !important;
}

/* Streamlit red accent replacement */
[data-testid="stSidebar"] input:checked + div,
[data-testid="stSidebar"] [aria-selected="true"] {
    background-color: #E7B8BC !important;
    border-color: #C47F91 !important;
}

/* Dropdown options */
[data-baseweb="popover"] [role="option"] {
    background-color: #F8F1ED !important;
    color: #492536 !important;
}

[data-baseweb="popover"] [role="option"]:hover {
    background-color: #E7B8BC !important;
}
/* =====================================
   MULTISELECT TAGS - REMOVE RED
===================================== */

[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="tag"],
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="tag"] > span {
    background: #E7B8BC !important;
    background-color: #E7B8BC !important;
    border: 1px solid #C47F91 !important;
    color: #492536 !important;
}

/* Tag text */
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="tag"] span {
    color: #492536 !important;
    -webkit-text-fill-color: #492536 !important;
}

/* Remove icon */
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="tag"] svg {
    color: #492536 !important;
    fill: #492536 !important;
}

/* Tag hover */
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="tag"]:hover {
    background-color: #D9A5AE !important;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. LOAD DATABASE
# =========================================================

@st.cache_data
def load_data():

    if not DB_PATH.exists():
        raise FileNotFoundError(
            f"Database file was not found: {DB_PATH}"
        )

    query = """
    SELECT
        f.date_key,
        f.store_key,
        f.dept_key,
        f.weekly_sales,
        f.temperature,
        f.fuel_price,
        f.cpi,
        f.unemployment,
        f.has_markdown,
        f.total_markdown,

        d.full_date,
        d.year,
        d.quarter,
        d.month,
        d.month_name,
        d.week_of_year,
        d.week_of_month,
        d.is_holiday,
        d.holiday_name,

        s.store_id,
        s.store_type,
        s.store_size,

        dep.dept_id

    FROM Fact_Sales f

    LEFT JOIN Dim_Date d
        ON f.date_key = d.date_key

    LEFT JOIN Dim_Store s
        ON f.store_key = s.store_key

    LEFT JOIN Dim_Department dep
        ON f.dept_key = dep.dept_key
    """

    with sqlite3.connect(DB_PATH) as conn:
        data = pd.read_sql_query(query, conn)

    data["full_date"] = pd.to_datetime(data["full_date"])
    data["is_holiday"] = data["is_holiday"].fillna(0).astype(int)
    data["total_markdown"] = pd.to_numeric(
      data["total_markdown"], errors="coerce"
    ).fillna(0)

    return data


try:
    df = load_data()
except Exception as error:
    st.error(f"Database loading error: {error}")
    st.stop()


# =========================================================
# 4. PREPARE STORE-WEEK DATA
# =========================================================

# Fact_Sales contains one row per store, department and week.
# Store-level weekly sales must be aggregated across departments.
# Markdown is a store-week feature, so do NOT sum its repeated
# value across department rows.

store_week_all = (
    df.sort_values(["store_id", "date_key", "dept_id"])
    .groupby(["store_id", "date_key"], as_index=False)
    .agg(
        store_week_sales=("weekly_sales", "sum"),
        full_date=("full_date", "first"),
        year=("year", "first"),
        month=("month", "first"),
        month_name=("month_name", "first"),
        week_of_year=("week_of_year", "first"),
        is_holiday=("is_holiday", "first"),
        holiday_name=("holiday_name", "first"),
        store_type=("store_type", "first"),
        store_size=("store_size", "first"),
        total_markdown=("total_markdown", "first")
    )
)

# Use each store's full-history average as its peak threshold.
store_averages = (
    store_week_all.groupby("store_id")["store_week_sales"]
    .mean()
)

store_week_all["store_average"] = (
    store_week_all["store_id"].map(store_averages)
)

store_week_all["is_peak"] = (
    store_week_all["store_week_sales"]
    > 1.5 * store_week_all["store_average"]
)


# =========================================================
# 5. SIDEBAR FILTERS
# =========================================================

st.sidebar.markdown(
    "<h2 style='color:white;'>RETAIL INSIGHTS</h2>",
    unsafe_allow_html=True
)

st.sidebar.caption("DASHBOARD FILTERS")
st.sidebar.divider()

min_date = df["full_date"].min().date()
max_date = df["full_date"].max().date()

date_range = st.sidebar.date_input(
    "Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date = min_date
    end_date = max_date

if start_date > end_date:
    st.sidebar.error("Start date must be before end date.")
    st.stop()

all_types = sorted(df["store_type"].dropna().unique())

selected_types = st.sidebar.multiselect(
    "Store Type",
    options=all_types,
    default=all_types,
    format_func=lambda x: f"Type {x}"
)

available_stores = sorted(
    df[df["store_type"].isin(selected_types)]["store_id"]
    .dropna().unique()
)

selected_stores = st.sidebar.multiselect(
    "Stores",
    options=available_stores,
    default=available_stores,
    format_func=lambda x: f"Store {x}"
)

available_departments = sorted(
    df["dept_id"].dropna().unique()
)

selected_departments = st.sidebar.multiselect(
    "Departments",
    options=available_departments,
    default=available_departments,
    format_func=lambda x: f"Department {x}"
)

holiday_option = st.sidebar.selectbox(
    "Week Type",
    [
        "All Weeks",
        "Holiday Weeks",
        "Non-Holiday Weeks"
    ]
)

st.sidebar.divider()
st.sidebar.caption(
    "Data: Retail Data Analytics Dataset"
)


# =========================================================
# 6. APPLY FILTERS
# =========================================================

date_store_mask = (
    (store_week_all["full_date"].dt.date >= start_date)
    & (store_week_all["full_date"].dt.date <= end_date)
    & (store_week_all["store_type"].isin(selected_types))
    & (store_week_all["store_id"].isin(selected_stores))
)

store_week_period = store_week_all[
    date_store_mask
].copy()

# Department selection applies to department-level sales analysis.
sales_mask = (
    (df["full_date"].dt.date >= start_date)
    & (df["full_date"].dt.date <= end_date)
    & (df["store_type"].isin(selected_types))
    & (df["store_id"].isin(selected_stores))
    & (df["dept_id"].isin(selected_departments))
)

filtered_df = df[sales_mask].copy()

# Holiday selection applies to displayed sales and peak-week counts.
if holiday_option == "Holiday Weeks":
    filtered_df = filtered_df[filtered_df["is_holiday"] == 1]
    store_week_display = store_week_period[
        store_week_period["is_holiday"] == 1
    ].copy()

elif holiday_option == "Non-Holiday Weeks":
    filtered_df = filtered_df[filtered_df["is_holiday"] == 0]
    store_week_display = store_week_period[
        store_week_period["is_holiday"] == 0
    ].copy()

else:
    store_week_display = store_week_period.copy()

if (
    filtered_df.empty
    or store_week_period.empty
    or store_week_display.empty
):
    st.warning(
        "No data found for the selected filters. "
        "Please change your filter selection."
    )
    st.stop()


# =========================================================
# 7. KPI CALCULATIONS
# =========================================================

# KPI 1: Total sales in the selected department/store/date scope.
total_sales = filtered_df["weekly_sales"].sum()

# Average sales per department-week.
department_week = (
    filtered_df.groupby(["dept_id", "date_key"])["weekly_sales"]
    .sum()
)

avg_department_week_sales = (
    department_week.mean() if not department_week.empty else 0
)

# Average store-week sales in the selected scope.
avg_store_week_sales = (
    store_week_display["store_week_sales"].mean()
    if not store_week_display.empty else 0
)

# KPI 4: Holiday uplift.
# Calculate before applying the holiday-only display filter.
holiday_avg = store_week_period.loc[
    store_week_period["is_holiday"] == 1,
    "store_week_sales"
].mean()

normal_avg = store_week_period.loc[
    store_week_period["is_holiday"] == 0,
    "store_week_sales"
].mean()

if pd.notna(normal_avg) and normal_avg != 0 and pd.notna(holiday_avg):
    holiday_uplift = (holiday_avg - normal_avg) / normal_avg * 100
else:
    holiday_uplift = None

# KPI 5: Peak store-weeks.
peak_count = int(store_week_display["is_peak"].sum())

display_sales_total = store_week_display["store_week_sales"].sum()

peak_sales_total = store_week_display.loc[
    store_week_display["is_peak"],
    "store_week_sales"
].sum()

peak_share = (
    peak_sales_total / display_sales_total * 100
    if display_sales_total > 0 else 0
)

# KPI 7: Weekly store sales divided by store size.
store_week_display["sales_per_size"] = (
    store_week_display["store_week_sales"]
    / store_week_display["store_size"].replace(0, pd.NA)
)

sales_per_size = store_week_display["sales_per_size"].mean()


# =========================================================
# 8. MARKDOWN EFFECT
# =========================================================

# Markdown data is available from November 2011 onward.
markdown_all = store_week_all[
    store_week_all["full_date"] >= pd.Timestamp("2011-11-11")
].copy()

# Store-specific median uses the full available markdown history.
markdown_all["store_median_markdown"] = (
    markdown_all.groupby("store_id")["total_markdown"]
    .transform("median")
)

markdown_all["markdown_level"] = (
    markdown_all["total_markdown"]
    > markdown_all["store_median_markdown"]
).map({
    True: "High Markdown",
    False: "Low Markdown"
})

# Apply selected store and date filters.
markdown_period = markdown_all[
    (markdown_all["full_date"].dt.date >= start_date)
    & (markdown_all["full_date"].dt.date <= end_date)
    & (markdown_all["store_type"].isin(selected_types))
    & (markdown_all["store_id"].isin(selected_stores))
].copy()

if holiday_option == "Holiday Weeks":
    markdown_display = markdown_period[
        markdown_period["is_holiday"] == 1
    ].copy()
elif holiday_option == "Non-Holiday Weeks":
    markdown_display = markdown_period[
        markdown_period["is_holiday"] == 0
    ].copy()
else:
    markdown_display = markdown_period.copy()


def calculate_markdown_effect(data):

    high = data[
        data["markdown_level"] == "High Markdown"
    ]["store_week_sales"].mean()

    low = data[
        data["markdown_level"] == "Low Markdown"
    ]["store_week_sales"].mean()

    if pd.notna(high) and pd.notna(low) and low != 0:
        return (high - low) / low * 100

    return None


markdown_effect_all = calculate_markdown_effect(markdown_period)

markdown_nonholiday = calculate_markdown_effect(
    markdown_period[markdown_period["is_holiday"] == 0]
)


# =========================================================
# 9. HEADER
# =========================================================

st.markdown("""
<div class="main-header">
    <h1>Retail Intelligence Dashboard</h1>
    <p>Weekly Sales Performance &nbsp; | &nbsp;
    Demand Patterns &nbsp; | &nbsp; Store Analytics</p>
</div>
""", unsafe_allow_html=True)

st.markdown(
    f"<p style='color:#8A737B;font-size:12px;'>"
    f"Reporting period: {start_date:%d %b %Y} – {end_date:%d %b %Y}"
    f"</p>",
    unsafe_allow_html=True
)


# =========================================================
# 10. KPI CARDS
# =========================================================

st.markdown(
    '<div class="section-heading">Executive Overview</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'Key indicators based on the selected filters.'
    '</div>',
    unsafe_allow_html=True
)

k1, k2, k3, k4 = st.columns(4)

k1.metric(
    "Total Sales",
    f"${total_sales:,.0f}"
)

k2.metric(
    "Avg. Department-Week Sales",
    f"${avg_department_week_sales:,.0f}"
)

k3.metric(
    "Avg. Store-Week Sales",
    f"${avg_store_week_sales:,.0f}"
)

k4.metric(
    "Peak Store-Weeks",
    f"{peak_count:,}"
)

k5, k6, k7 = st.columns(3)

k5.metric(
    "Peak Sales Share",
    f"{peak_share:.1f}%"
)

k6.metric(
    "Holiday Uplift",
    f"{holiday_uplift:+.1f}%" if holiday_uplift is not None else "N/A"
)

k7.metric(
    "Sales per Store Size",
    f"${sales_per_size:.3f}" if pd.notna(sales_per_size) else "N/A"
)


# =========================================================
# 11. WEEKLY SALES TREND
# =========================================================

st.divider()

st.markdown(
    '<div class="section-heading">Sales Performance</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'Track weekly sales movement over the selected period.'
    '</div>',
    unsafe_allow_html=True
)

weekly_trend = (
    filtered_df.groupby("full_date", as_index=False)
    ["weekly_sales"].sum()
)

fig_trend = px.line(
    weekly_trend,
    x="full_date",
    y="weekly_sales",
    markers=True,
    labels={
        "full_date": "Week",
        "weekly_sales": "Weekly Sales ($)"
    }
)

fig_trend.update_traces(
    line=dict(color=WINE, width=3),
    marker=dict(color=BLUSH, size=6)
)

fig_trend.update_layout(
    template="plotly_white",
    height=370,
    margin=dict(l=20, r=20, t=25, b=20),
    hovermode="x unified",
    showlegend=False
)

st.plotly_chart(fig_trend, use_container_width=True)


# =========================================================
# 12. STORE ANALYSIS
# =========================================================

st.markdown(
    '<div class="section-heading">Store Performance</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'Compare store sales and understand performance by store type.'
    '</div>',
    unsafe_allow_html=True
)

left, right = st.columns(2)

store_sales = (
    filtered_df.groupby("store_id", as_index=False)
    ["weekly_sales"].sum()
    .sort_values("weekly_sales", ascending=False)
)

with left:
    fig_store = px.bar(
        store_sales,
        x="store_id",
        y="weekly_sales",
        labels={
            "store_id": "Store",
            "weekly_sales": "Sales ($)"
        },
        color_discrete_sequence=[WINE]
    )

    fig_store.update_layout(
        title="Total Sales by Store",
        template="plotly_white",
        height=360,
        margin=dict(l=15, r=15, t=55, b=20),
        xaxis_title="Store",
        yaxis_title="Sales ($)"
    )

    st.plotly_chart(fig_store, use_container_width=True)

with right:
    type_sales = (
        filtered_df.groupby("store_type", as_index=False)
        ["weekly_sales"].sum()
    )

    fig_type = px.pie(
        type_sales,
        names="store_type",
        values="weekly_sales",
        hole=0.58,
        color_discrete_sequence=CHART_COLORS
    )

    fig_type.update_layout(
        title="Sales Mix by Store Type",
        template="plotly_white",
        height=360,
        margin=dict(l=15, r=15, t=55, b=20)
    )

    st.plotly_chart(fig_type, use_container_width=True)


# =========================================================
# 13. DEPARTMENT ANALYSIS
# =========================================================

st.markdown(
    '<div class="section-heading">Department Insights</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'Identify the departments contributing most to sales.'
    '</div>',
    unsafe_allow_html=True
)

department_sales = (
    filtered_df.groupby("dept_id", as_index=False)
    ["weekly_sales"].sum()
    .nlargest(10, "weekly_sales")
    .sort_values("weekly_sales", ascending=True)
)

# Use readable category labels instead of a numeric axis to avoid overlap.
department_sales["department_label"] = (
    "Department " + department_sales["dept_id"].astype(int).astype(str)
)

fig_dept = px.bar(
    department_sales,
    x="weekly_sales",
    y="department_label",
    orientation="h",
    text="weekly_sales",
    labels={
        "department_label": "Department",
        "weekly_sales": "Sales ($)"
    },
    color_discrete_sequence=[DUSTY_PINK]
)

fig_dept.update_traces(
    texttemplate="$%{x:,.0f}",
    textposition="outside",
    cliponaxis=False,
    marker_line_width=0
)

fig_dept.update_layout(
    title="Top 10 Departments by Sales",
    template="plotly_white",
    height=470,
    margin=dict(l=35, r=95, t=60, b=35),
    yaxis=dict(
        type="category",
        title="",
        tickfont=dict(size=12),
        categoryorder="array",
        categoryarray=department_sales["department_label"].tolist()
    ),
    xaxis=dict(
        title="Sales ($)",
        tickformat=",.0f",
        gridcolor="#EADDE0",
        zeroline=False
    ),
    uniformtext_minsize=10,
    uniformtext_mode="hide"
)

st.plotly_chart(fig_dept, use_container_width=True)


# =========================================================
# 14. HOLIDAY ANALYSIS
# =========================================================

st.markdown(
    '<div class="section-heading">Holiday Impact</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'Compare average total store-week sales during holiday and normal weeks. '
    'This comparison uses all departments.'
    '</div>',
    unsafe_allow_html=True
)

holiday_comparison = pd.DataFrame({
    "Week Type": ["Normal Week", "Holiday Week"],
    "Average Sales": [normal_avg, holiday_avg]
})

holiday_comparison = holiday_comparison.dropna()

if not holiday_comparison.empty:
    fig_holiday = px.bar(
        holiday_comparison,
        x="Week Type",
        y="Average Sales",
        color="Week Type",
        color_discrete_map={
            "Normal Week": WINE,
            "Holiday Week": BLUSH
        },
        labels={"Average Sales": "Average Store-Week Sales ($)"}
    )

    fig_holiday.update_layout(
        title="Holiday vs Normal Week Sales",
        template="plotly_white",
        height=350,
        showlegend=False
    )

    st.plotly_chart(fig_holiday, use_container_width=True)
else:
    st.info("Not enough holiday and normal-week data for comparison.")


# =========================================================
# 15. PEAK WEEK ANALYSIS
# =========================================================

st.markdown(
    '<div class="section-heading">Peak Week Analysis</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'A peak week is a store-week with sales greater than 1.5 times '
    'that store’s full-history average. This calculation uses all departments.'
    '</div>',
    unsafe_allow_html=True
)

peak_trend = (
    store_week_display.groupby("full_date", as_index=False)
    .agg(
        total_store_sales=("store_week_sales", "sum"),
        peak_stores=("is_peak", "sum")
    )
)

fig_peak = go.Figure()

fig_peak.add_trace(
    go.Bar(
        x=peak_trend["full_date"],
        y=peak_trend["peak_stores"],
        name="Stores with Peak Weeks",
        marker_color=BLUSH
    )
)

fig_peak.update_layout(
    title="Number of Stores Experiencing Peak Weeks",
    template="plotly_white",
    height=350,
    xaxis_title="Week",
    yaxis_title="Number of Stores",
    margin=dict(l=20, r=20, t=55, b=20)
)

st.plotly_chart(fig_peak, use_container_width=True)


# =========================================================
# 16. MARKDOWN ANALYSIS
# =========================================================

st.markdown(
    '<div class="section-heading">Markdown Impact</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'Markdown comparison starts from November 2011. '
    'High markdown means above the store-specific median.'
    '</div>',
    unsafe_allow_html=True
)

m1, m2, m3 = st.columns(3)

with m1:
    st.metric(
        "Markdown Effect – All Weeks",
        f"{markdown_effect_all:+.2f}%"
        if markdown_effect_all is not None else "N/A"
    )

with m2:
    st.metric(
        "Markdown Effect – Non-Holiday Weeks",
        f"{markdown_nonholiday:+.2f}%"
        if markdown_nonholiday is not None else "N/A"
    )

with m3:
    st.metric(
        "Store-Weeks Used",
        f"{len(markdown_period):,}"
    )

if not markdown_display.empty:
    markdown_chart = (
        markdown_display.groupby("markdown_level", as_index=False)
        ["store_week_sales"].mean()
    )

    fig_markdown = px.bar(
        markdown_chart,
        x="markdown_level",
        y="store_week_sales",
        color="markdown_level",
        color_discrete_map={
            "Low Markdown": WINE,
            "High Markdown": BLUSH
        },
        labels={
            "markdown_level": "Markdown Level",
            "store_week_sales": "Average Store-Week Sales ($)"
        }
    )

    fig_markdown.update_layout(
        title="Average Sales: High vs Low Markdown",
        template="plotly_white",
        height=350,
        showlegend=False
    )

    st.plotly_chart(fig_markdown, use_container_width=True)

else:
    st.info(
        "Markdown analysis is unavailable for this selected period. "
        "The dataset provides markdown information from November 2011."
    )



# =========================================================
# 17. STORE WEEK SALES TABLE
# =========================================================

st.markdown(
    '<div class="section-heading">Store-Level Weekly Sales</div>',
    unsafe_allow_html=True
)

store_table = store_week_display[
    [
        "full_date",
        "store_id",
        "store_type",
        "store_week_sales",
        "store_average",
        "is_peak",
        "is_holiday",
        "store_size"
    ]
].copy()

store_table = store_table.rename(columns={
    "full_date": "Week",
    "store_id": "Store",
    "store_type": "Store Type",
    "store_week_sales": "Weekly Sales",
    "store_average": "Store Average",
    "is_peak": "Peak Week",
    "is_holiday": "Holiday",
    "store_size": "Store Size"
})

store_table["Peak Week"] = store_table["Peak Week"].map({
    True: "Yes",
    False: "No"
})

store_table["Holiday"] = store_table["Holiday"].map({
    1: "Yes",
    0: "No"
})

st.dataframe(
    store_table.sort_values(
        ["Week", "Store"],
        ascending=[False, True]
    ),
    use_container_width=True,
    hide_index=True
)


# =========================================================
# 18. EXPORT
# =========================================================

csv_data = filtered_df.to_csv(index=False).encode("utf-8-sig")

st.download_button(
    label="Download Filtered Department Sales (CSV)",
    data=csv_data,
    file_name="retail_filtered_sales.csv",
    mime="text/csv"
)

store_csv = store_table.to_csv(index=False).encode("utf-8-sig")

st.download_button(
    label="Download Store-Week Analysis (CSV)",
    data=store_csv,
    file_name="retail_store_week_analysis.csv",
    mime="text/csv"
)



# =========================================================
# 19. TEST CHECKLIST
# =========================================================

with st.expander("Dashboard Validation Checklist"):

    st.markdown("**Manual checks to perform before submission:**")

    checks = [
        "Dashboard opens without errors.",
        "Date filter changes the reporting period.",
        "Store Type filter updates available stores.",
        "Store and Department filters update sales results.",
        "Holiday filter changes the displayed weeks.",
        "Total Sales matches the filtered Fact_Sales sum.",
        "Peak weeks use each store's full-history average.",
        "Holiday uplift compares holiday and normal weeks.",
        "Markdown analysis excludes dates before November 2011.",
        "CSV exports contain the selected data."
    ]

    for i, check in enumerate(checks):
        st.checkbox(check, key=f"validation_check_{i}")

    completed = sum(
        st.session_state.get(f"validation_check_{i}", False)
        for i in range(len(checks))
    )

    st.progress(completed / len(checks))
    st.caption(f"Completed: {completed}/{len(checks)} checks")



# =========================================================
# 20. FOOTER
# =========================================================

st.divider()

st.markdown(
    '<div class="footer">'
    'RETAIL INTELLIGENCE DASHBOARD &nbsp; | &nbsp; '
    'BUSINESS INTELLIGENCE & DATA ANALYTICS'
    '</div>',
    unsafe_allow_html=True
)
