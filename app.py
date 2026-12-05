
import streamlit as st
import pandas as pd
from world_bank import fetch_data

st.set_page_config(
    page_title="EconPilot",
    page_icon="📊",
    layout="wide"
)

# Dashboard heading
st.title("📊 EconPilot")
st.subheader("Open-Source Economic Intelligence Toolkit")
st.write(
    "Explore, visualize and download real-world economic data."
)

# Available countries
countries = {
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

indicators = {
    "GDP Growth": "gdp",
    "Inflation": "inflation",
    "Unemployment": "unemployment"
}

# Sidebar controls
st.sidebar.header("Analysis Settings")

country = st.sidebar.selectbox(
    "Select Country",
    list(countries.keys())
)

indicator = st.sidebar.selectbox(
    "Select Economic Indicator",
    list(indicators.keys())
)

years = st.sidebar.slider(
    "Select Year Range",
    min_value=2000,
    max_value=2024,
    value=(2000, 2024)
)

# Cache data for one hour
@st.cache_data(ttl=3600)
def load_data(country_code, indicator_code):
    return fetch_data(country_code, indicator_code)

try:
    with st.spinner("Retrieving World Bank data..."):
        rows = load_data(
            countries[country],
            indicators[indicator]
        )

    if not rows:
        st.warning("No economic data available.")
        st.stop()

    df = pd.DataFrame(rows)

    df = df[
        df["year"].between(years[0], years[1])
    ].sort_values("year")

    if df.empty:
        st.warning("No data for the selected years.")
        st.stop()

    st.header(f"{country} — {indicator}")

    # Summary statistics
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        f'Latest ({df.iloc[-1]["year"]})',
        f'{df.iloc[-1]["value"]:.2f}%'
    )

    col2.metric(
        "Average",
        f'{df["value"].mean():.2f}%'
    )

    col3.metric(
        "Highest",
        f'{df["value"].max():.2f}%'
    )

    col4.metric(
        "Lowest",
        f'{df["value"].min():.2f}%'
    )

    # Economic trend visualization
    st.subheader("Economic Trend (%)")

    st.line_chart(
        df,
        x="year",
        y="value"
    )

    # Economic dataset
    st.subheader("Economic Dataset")
    st.dataframe(df, hide_index=True)

    # CSV download
    st.download_button(
        label="Download Dataset as CSV",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name=f"{countries[country]}_{indicators[indicator]}.csv",
        mime="text/csv"
    )

    st.caption(
        "Source: World Bank Open Data. "
        "Missing observations are excluded."
    )

except Exception as error:
    st.error(f"Unable to retrieve economic data: {error}")

st.divider()
st.markdown(
    "**EconPilot** | Open-source economics and data science project"
)
st.markdown(
    "[GitHub Repository]"
    "(https://github.com/darshankumarparmar123-blip/econpilot)"
)
