import pandas as pd
import streamlit as st
import plotly.express as px

from src.analytics import calculate_kpis


st.set_page_config(
    page_title="Email Intelligence Dashboard",
    page_icon="📧",
    layout="wide",
)

st.title("📧 Email Intelligence Dashboard")

st.write(
    "An interactive dashboard for monitoring email volume, "
    "sender activity and communication patterns."
)

# Load public synthetic dataset
df = pd.read_csv("sample_data/sample_emails.csv")

df["date"] = pd.to_datetime(df["date"], errors="coerce")
df = df.dropna(subset=["date"])

# Sidebar filters
st.sidebar.header("Dashboard Filters")

# Date range
min_date = df["date"].min().date()
max_date = df["date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)

# Sender filter
senders = sorted(df["sender"].dropna().unique())

selected_senders = st.sidebar.multiselect(
    "Select senders",
    options=senders,
    default=senders,
)

# Reply filter
reply_filter = st.sidebar.selectbox(
    "Email type",
    ["All emails", "Replies only", "Original emails"],
)

# Apply filters
filtered_df = df.copy()

if len(selected_dates) == 2:
    start_date, end_date = selected_dates

    filtered_df = filtered_df[
        filtered_df["date"].dt.date.between(start_date, end_date)
    ]

filtered_df = filtered_df[
    filtered_df["sender"].isin(selected_senders)
]

if reply_filter == "Replies only":
    filtered_df = filtered_df[filtered_df["is_reply"] == True]

elif reply_filter == "Original emails":
    filtered_df = filtered_df[filtered_df["is_reply"] == False]

# Calculate KPIs using filtered data
selected_categories = st.sidebar.multiselect(
    "Select categories",
    options=sorted(df["category"].dropna().unique()),
    default=sorted(df["category"].dropna().unique()),
)

filtered_df = filtered_df[
    filtered_df["category"].isin(selected_categories)
]

kpis = calculate_kpis(filtered_df)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    label="Total emails",
    value=kpis["total_emails"],
)

col2.metric(
    label="Unique senders",
    value=kpis["unique_senders"],
)

col3.metric(
    label="Replies",
    value=kpis["replies"],
)

col4.metric(
    label="Reply rate",
    value=f"{kpis['reply_rate']}%",
)

st.divider()

st.subheader("Email Volume Over Time")

emails_by_day = (
    filtered_df.groupby(
        filtered_df["date"].dt.date
    )
    .size()
    .reset_index(name="emails")
)

emails_by_day.columns = ["date", "emails"]

emails_by_day["date"] = pd.to_datetime(
    emails_by_day["date"]
)

fig_timeline = px.line(
    emails_by_day,
    x="date",
    y="emails",
    markers=True,
)

fig_timeline.update_traces(
    line=dict(
        color="#4DA8FF",
        width=3,
    ),
    marker=dict(size=6),
)

fig_timeline.update_layout(
    xaxis_title="Date",
    yaxis_title="Number of emails",
    xaxis=dict(
        tickformat="%d %b",
        nticks=10,
    ),
    hovermode="x unified",
    height=400,
    margin=dict(l=20, r=20, t=20, b=30),
)

st.plotly_chart(
    fig_timeline,
    use_container_width=True,
)

col_left, col_right = st.columns(2)

with col_left:

    st.subheader("Email activity by hour")

    emails_by_hour = (
        filtered_df.groupby("hour")
        .size()
        .reset_index(name="emails")
    )

    st.bar_chart(
        emails_by_hour,
        x="hour",
        y="emails",
    )


with col_right:

    st.subheader("Top senders")

    top_senders = (
        filtered_df["sender"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    top_senders.columns = ["sender", "emails"]

    fig_senders = px.bar(
        top_senders,
        x="sender",
        y="emails",
        color="emails",
        color_continuous_scale="Blues",
    )

    fig_senders.update_layout(
        xaxis_tickangle=-45,
        xaxis_title="Sender",
        yaxis_title="Emails",
        coloraxis_showscale=False,
        margin=dict(l=20, r=20, t=20, b=90),
        height=400,
    )

    st.plotly_chart(
        fig_senders,
        use_container_width=True,
    )

st.divider()

st.subheader("Email Categories")

category_counts = (
    filtered_df["category"]
    .value_counts()
    .reset_index()
)

category_counts.columns = ["category", "emails"]

fig_categories = px.bar(
    category_counts,
    x="category",
    y="emails",
    color="category",
)

fig_categories.update_layout(
    xaxis_tickangle=-45,
    xaxis_title="Category",
    yaxis_title="Emails",
    showlegend=False,
    margin=dict(l=20, r=20, t=20, b=90),
)

st.plotly_chart(
    fig_categories,
    use_container_width=True,
)

# ==================================================
# AUTOMATIC INSIGHTS
# ==================================================

st.divider()

st.subheader("Automatic Insights")

if filtered_df.empty:
    st.info("No data available for the selected filters.")

else:
    total = len(filtered_df)

    # Most frequent category
    top_category = filtered_df["category"].value_counts().idxmax()

    category_count = (
        filtered_df["category"] == top_category
    ).sum()

    category_percentage = round(
        category_count / total * 100, 1
    )

    # Peak activity hour
    peak_hour = int(
        filtered_df["hour"].mode().iloc[0]
    )

    # Reply percentage
    reply_percentage = round(
        filtered_df["is_reply"].sum() / total * 100, 1
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info(
            f"Top category: {top_category}\n\n"
            f"{category_percentage}% of selected emails"
        )

    with col2:
        st.info(
            f"Peak activity hour: {peak_hour}:00"
        )

    with col3:
        st.info(
            f"Reply rate: {reply_percentage}%"
        )

# ==================================================
# DATA EXPLORER
# ==================================================

st.divider()

st.subheader("Data Explorer")

st.write(
    "Explore individual email records, search by subject "
    "and download the filtered dataset."
)

# Search input
search_query = st.text_input(
    "Search email subjects",
    placeholder="e.g. pricing, invoice, support...",
)

# Create a separate DataFrame for exploration
explorer_df = filtered_df.copy()

# Apply subject search
if search_query:
    explorer_df = explorer_df[
        explorer_df["subject"]
        .fillna("")
        .str.contains(search_query, case=False, regex=False)
    ]

# Display number of matching records
st.write(f"**Records found:** {len(explorer_df)}")

# Select columns for display
display_columns = [
    "date",
    "sender",
    "subject",
    "category",
    "is_reply",
]

# Interactive table
st.dataframe(
    explorer_df[display_columns],
    use_container_width=True,
    hide_index=True,
)

# Export the explored dataset
csv_data = explorer_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download explored data (CSV)",
    data=csv_data,
    file_name="email_intelligence_explorer.csv",
    mime="text/csv",
)


st.caption(
    "Originally built with Python, Pandas, Outlook and Streamlit."
)
