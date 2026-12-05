
import math
import streamlit as st
import pandas as pd

from ai_engine import generate_response, MODEL
from world_bank import fetch_data
from econometrics import prepare_data, run_regression

st.set_page_config(
    page_title="EconPilot AI",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 EconPilot AI")
st.subheader("AI-Powered Economic Research Assistant")

st.write(
    "Explore economic concepts, interpret real-world "
    "data, understand regression results and develop "
    "research questions with artificial intelligence."
)

st.caption(f"Powered by Google Gemini | {MODEL}")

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

# Assistant configuration
st.sidebar.header("AI Assistant Settings")

mode = st.sidebar.radio(
    "Assistant Mode",
    [
        "Economics Tutor",
        "Data Interpretation",
        "Regression Analysis",
        "Research Assistant"
    ]
)

if mode in ["Data Interpretation", "Regression Analysis"]:

    country = st.sidebar.selectbox(
        "Country",
        list(COUNTRIES.keys())
    )

    years = st.sidebar.slider(
        "Year Range",
        2000, 2024, (2000, 2024)
    )

if mode == "Data Interpretation":

    indicator = st.sidebar.selectbox(
        "Economic Indicator",
        list(INDICATORS.keys())
    )

if mode == "Regression Analysis":

    dependent = st.sidebar.selectbox(
        "Dependent Variable (Y)",
        list(INDICATORS.keys())
    )

    independent = st.sidebar.selectbox(
        "Independent Variable (X)",
        [i for i in INDICATORS if i != dependent]
    )

# Example questions
examples = {
    "Economics Tutor":
        "Explain heteroskedasticity with a simple example.",

    "Data Interpretation":
        "Explain the major trends and changes in this dataset.",

    "Regression Analysis":
        "Explain the regression coefficients, R-squared, "
        "statistical significance and model limitations.",

    "Research Assistant":
        "Suggest research questions about inflation "
        "and economic growth in Pakistan."
}

st.info(
    "Example question: " + examples[mode]
)

# API credentials are supplied by each user.
st.subheader("Connect to Gemini")

st.markdown(
    "Get your own API key from "
    "[Google AI Studio](https://aistudio.google.com/apikey)."
)

st.caption(
    "Use a free-tier project if you want to avoid charges. "
    "Usage and billing depend on your Google API account."
)

st.warning(
    "Your question and selected public economic data "
    "will be sent to Google Gemini. Free-tier content "
    "may be used to improve Google's products. "
    "Do not enter confidential information."
)


@st.cache_data(ttl=3600)
def load_data(country_code, indicator_code):
    return fetch_data(country_code, indicator_code)


def safe_number(value):
    """Convert non-finite statistical values to None."""
    value = float(value)
    return round(value, 8) if math.isfinite(value) else None


# Submit one request per button click
with st.form("ai_assistant_form", clear_on_submit=True):

    api_key = st.text_input(
        "Your Gemini API Key",
        type="password"
    )

    question = st.text_area(
        "Ask EconPilot AI",
        placeholder=examples[mode],
        height=150,
        max_chars=4000
    )

    consent = st.checkbox(
        "I agree to send my question and selected "
        "economic context to Google Gemini."
    )

    submitted = st.form_submit_button(
        "Generate AI Analysis",
        type="primary"
    )


if submitted:

    if not api_key.strip():
        st.error("Please enter your Gemini API key.")
        st.stop()

    if not question.strip():
        st.error("Please enter a question.")
        st.stop()

    if not consent:
        st.warning("Please confirm the data-sharing notice.")
        st.stop()

    context = {}

    # Retrieve actual World Bank observations
    try:

        if mode == "Data Interpretation":

            rows = load_data(
                COUNTRIES[country],
                INDICATORS[indicator]
            )

            df = pd.DataFrame(
                rows, columns=["year", "value"]
            )

            df = df[
                df["year"].between(years[0], years[1])
            ].sort_values("year")

            df = df.dropna()

            if df.empty:
                raise ValueError(
                    "No data available for this selection."
                )

            context = {
                "source": "World Bank Open Data",
                "country": country,
                "indicator": indicator,
                "unit": "percent",
                "requested_year_range": list(years),
                "observations": len(df),
                "average": safe_number(df["value"].mean()),
                "maximum": safe_number(df["value"].max()),
                "minimum": safe_number(df["value"].min()),
                "annual_data": [
                    {
                        "year": int(row.year),
                        "value": safe_number(row.value)
                    }
                    for row in df.itertuples()
                ]
            }

        # Calculate actual regression results
        elif mode == "Regression Analysis":

            x_rows = load_data(
                COUNTRIES[country],
                INDICATORS[independent]
            )

            y_rows = load_data(
                COUNTRIES[country],
                INDICATORS[dependent]
            )

            data = prepare_data(
                x_rows, y_rows, years[0], years[1]
            )

            model, coefficients, results = run_regression(
                data
            )

            ci = model.conf_int(alpha=0.05)

            context = {
                "source": "World Bank Open Data",
                "method": "Simple OLS with intercept",
                "country": country,
                "dependent_variable": dependent,
                "independent_variable": independent,
                "requested_year_range": list(years),
                "matched_years": [
                    int(y) for y in data["year"]
                ],
                "observations": int(model.nobs),
                "intercept": safe_number(
                    model.params["const"]
                ),
                "slope": safe_number(
                    model.params["X"]
                ),
                "r_squared": safe_number(
                    model.rsquared
                ),
                "adjusted_r_squared": safe_number(
                    model.rsquared_adj
                ),
                "correlation": safe_number(
                    data["X"].corr(data["Y"])
                ),
                "slope_standard_error": safe_number(
                    model.bse["X"]
                ),
                "slope_t_statistic": safe_number(
                    model.tvalues["X"]
                ),
                "slope_p_value": safe_number(
                    model.pvalues["X"]
                ),
                "slope_confidence_interval_95": [
                    safe_number(ci.loc["X", 0]),
                    safe_number(ci.loc["X", 1])
                ],
                "inference": "Conventional OLS standard errors",
                "limitations": [
                    "Association does not establish causation",
                    "Possible serial correlation",
                    "Possible non-stationarity",
                    "Possible omitted variable bias",
                    "Possible heteroskedasticity"
                ]
            }

    except Exception:
        st.error(
            "Unable to prepare economic data. "
            "Check the selected variables, years "
            "and World Bank connectivity."
        )
        st.stop()

    # Show the exact context before interpreting it
    if context:

        with st.expander(
            "Verified economic context sent to AI",
            expanded=False
        ):
            st.json(context)

    # Generate a real AI response
    try:

        with st.spinner("Gemini is analyzing your question..."):

            answer = generate_response(
                api_key=api_key,
                question=question,
                mode=mode,
                context=context
            )

        st.subheader("AI Analysis")

        st.text(answer)

        st.download_button(
            "Download AI Analysis",
            data=answer,
            file_name="econpilot_ai_analysis.txt",
            mime="text/plain"
        )

        st.caption(
            "Generated by Google Gemini. "
            "Numerical context is calculated by EconPilot."
        )

    except (RuntimeError, ValueError) as error:
        st.error(str(error))

    except Exception:
        st.error(
            "An unexpected AI service error occurred."
        )

st.divider()

st.warning(
    "AI-generated explanations can contain errors. "
    "Always verify statistical interpretations, "
    "economic claims and research references."
)

st.caption(
    "This assistant does not have live web search. "
    "Research suggestions are educational starting points."
)

st.markdown(
    "**EconPilot AI — v0.4.0-dev**"
)

st.markdown(
    "[GitHub Repository]"
    "(https://github.com/darshankumarparmar123-blip/econpilot)"
)
