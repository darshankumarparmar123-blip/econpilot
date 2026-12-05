
import streamlit as st
import pandas as pd
from world_bank import fetch_data

st.set_page_config(
    page_title="EconPilot",
    page_icon="📊",
    layout="wide"
)

st.title("📊 EconPilot")
st.subheader("Open-Source Economic Intelligence Toolkit")
st.write(
    "Explore, compare, visualize and download "
    "real-world economic data."
)

# Supported countries
COUNTRIES = {
    "Pakistan": "PAK",
    "India": "IND",
    "Bangladesh": "BGD",
    "Sri Lanka": "LKA",
    "China": "CHN",
    "United States": "USA",
    "United Kingdom": "GBR",
    "Germany": "DEU",
    "Japan": "JPN",
    "Saudi Arabia": "SAU"
}

INDICATORS = {
    "GDP Growth": "gdp",
    "Inflation": "inflation",
    "Unemployment": "unemployment"
}

# Sidebar settings
st.sidebar.header("Analysis Settings")

mode = st.sidebar.radio(
    "Analysis Mode",
    ["Single Country", "Country Comparison"]
)

indicator = st.sidebar.selectbox(
    "Economic Indicator",
    list(INDICATORS.keys())
)

years = st.sidebar.slider(
    "Year Range",
    min_value=2000,
    max_value=2024,
    value=(2000, 2024)
)

if mode == "Single Country":
    selected_countries = [
        st.sidebar.selectbox(
            "Select Country",
            list(COUNTRIES.keys())
        )
    ]
else:
    selected_countries = st.sidebar.multiselect(
        "Select Countries",
        list(COUNTRIES.keys()),
        default=["Pakistan", "India", "Bangladesh"]
    )

# Cache API results for one hour
@st.cache_data(ttl=3600)
def load_data(country_code, indicator_code):
    return fetch_data(country_code, indicator_code)


if not selected_countries:
    st.info("Please select at least one country.")
    st.stop()

if mode == "Country Comparison" and len(selected_countries) < 2:
    st.info("Select at least two countries to compare.")
    st.stop()

# Retrieve and combine datasets
datasets = []

with st.spinner("Retrieving World Bank data..."):
    for country in selected_countries:
        try:
            rows = load_data(
                COUNTRIES[country],
                INDICATORS[indicator]
            )

            if not rows:
                st.warning(f"No data available for {country}.")
                continue

            frame = pd.DataFrame(rows)
            frame["country"] = country

            frame = frame[
                frame["year"].between(years[0], years[1])
            ].copy()

            if frame.empty:
                st.warning(
                    f"No observations for {country} "
                    "in the selected period."
                )
                continue

            datasets.append(frame)

        except Exception as error:
            st.warning(f"Unable to load {country}: {error}")

if not datasets:
    st.error("No economic data could be retrieved.")
    st.stop()

df = pd.concat(datasets, ignore_index=True)
df = df.sort_values(["country", "year"])

# Single-country analysis
if mode == "Single Country":

    st.header(f"{selected_countries[0]} — {indicator}")

    col1, col2, col3, col4 = st.columns(4)

    latest = df.iloc[-1]

    col1.metric(
        f'Latest ({latest["year"]})',
        f'{latest["value"]:.2f}%'
    )

    col2.metric("Average", f'{df["value"].mean():.2f}%')
    col3.metric("Highest", f'{df["value"].max():.2f}%')
    col4.metric("Lowest", f'{df["value"].min():.2f}%')

# Multi-country analysis
else:

    st.header(f"Country Comparison — {indicator}")

    available_countries = df["country"].nunique()

    if available_countries < 2:
        st.warning(
            "Only one country returned data. "
            "A full comparison is unavailable."
        )

    col1, col2, col3 = st.columns(3)

    col1.metric("Countries with Data", available_countries)
    col2.metric("Total Observations", len(df))
    col3.metric("Selected Period", f"{years[0]}–{years[1]}")

# Economic trend visualization
st.subheader("Economic Trends (%)")

st.line_chart(
    df,
    x="year",
    y="value",
    color="country"
)

# Comparative summary statistics
if mode == "Country Comparison":

    st.subheader("Comparative Summary Statistics")

    summary = df.groupby("country")["value"].agg(
        Average="mean",
        Highest="max",
        Lowest="min",
        Std_Deviation="std",
        Observations="count"
    ).reset_index()

    summary = summary.round(2)

    st.dataframe(summary, hide_index=True)

    st.caption(
        "Statistics use available observations only. "
        "Countries may have different data coverage. "
        "Standard deviation requires at least two observations."
    )

    st.subheader("Latest Available Observations")

    latest_data = (
        df.sort_values("year")
        .groupby("country")
        .tail(1)
    )

    st.dataframe(
        latest_data[["country", "year", "value"]],
        hide_index=True
    )

    st.caption(
        "Latest observations may refer to different years."
    )

# Display and export dataset
st.subheader("Economic Dataset")

st.dataframe(df, hide_index=True)

st.download_button(
    label="Download Dataset as CSV",
    data=df.to_csv(index=False).encode("utf-8"),
    file_name=f"econpilot_{INDICATORS[indicator]}.csv",
    mime="text/csv"
)

st.caption(
    "Source: World Bank Open Data. "
    "All indicators are expressed as percentages. "
    "Missing observations are excluded."
)

st.info(
    "Economic statistics describe historical observations "
    "and should not be interpreted as causal relationships."
)

st.divider()

st.markdown(
    "**EconPilot v0.2.0-dev** | "
    "Open-source economics and data science project"
)

Closes #1

st.markdown(
    "[GitHub Repository]"
    "(https://github.com/darshankumarparmar123-blip/econpilot)"
)
