
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

from world_bank import fetch_data
from econometrics import prepare_data, run_regression

st.set_page_config(
    page_title="Econometrics Lab",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Econometrics Lab")
st.write(
    "Explore economic relationships using correlation "
    "and Ordinary Least Squares regression."
)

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

st.sidebar.header("Regression Settings")

country = st.sidebar.selectbox(
    "Country", list(COUNTRIES.keys())
)

dependent = st.sidebar.selectbox(
    "Dependent Variable (Y)",
    list(INDICATORS.keys())
)

independent = st.sidebar.selectbox(
    "Independent Variable (X)",
    [i for i in INDICATORS if i != dependent]
)

years = st.sidebar.slider(
    "Year Range",
    2000, 2024, (2000, 2024)
)

st.header(f"{country}: Regression Analysis")

st.latex(
    r"Y_t = \beta_0 + \beta_1 X_t + \varepsilon_t"
)

st.caption(
    f"Dependent variable: {dependent} | "
    f"Independent variable: {independent}"
)


@st.cache_data(ttl=3600)
def load_data(country_code, indicator_code):
    return fetch_data(country_code, indicator_code)


try:
    with st.spinner("Retrieving economic data..."):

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

        model, coefficients, results = run_regression(data)

except Exception as error:
    st.error(f"Unable to estimate regression: {error}")
    st.stop()

# Regression results
correlation = data["X"].corr(data["Y"])
slope = model.params["X"]
intercept = model.params["const"]
p_value = model.pvalues["X"]

st.subheader("Model Summary")

c1, c2, c3, c4 = st.columns(4)

c1.metric("R-squared", f"{model.rsquared:.4f}")
c2.metric("Correlation", f"{correlation:.4f}")
c3.metric("Observations", int(model.nobs))
c4.metric(
    "Adjusted R-squared",
    f"{model.rsquared_adj:.4f}"
)

st.caption(
    "Only years with observations for both variables "
    "are included in the regression."
)

if len(data) < 15:
    st.warning(
        "Small sample size. Statistical estimates "
        "may be unreliable."
    )

# Estimated regression equation
st.subheader("Estimated Regression Equation")

sign = "+" if slope >= 0 else "-"

st.latex(
    rf"\hat{{Y}} = {intercept:.4f} "
    rf"{sign} {abs(slope):.4f}X"
)

# Coefficient table
st.subheader("Regression Coefficients")

st.dataframe(coefficients.round(5))

st.caption(
    "Conventional OLS standard errors and "
    "95% confidence intervals."
)

# Regression visualization
st.subheader("Scatter Plot and Regression Line")

ordered = results.sort_values("X")

fig, ax = plt.subplots(figsize=(9, 5))

ax.scatter(
    results["X"],
    results["Y"],
    color="#2563eb",
    alpha=0.8,
    label="Actual observations"
)

ax.plot(
    ordered["X"],
    ordered["Fitted_Y"],
    color="#dc2626",
    linewidth=2,
    label="OLS fitted line"
)

ax.set_xlabel(f"{independent} (%)")
ax.set_ylabel(f"{dependent} (%)")
ax.set_title(f"{country}: {dependent} vs {independent}")
ax.legend()
ax.grid(alpha=0.2)

st.pyplot(fig)
plt.close(fig)

# Residual analysis
st.subheader("Residual Analysis")

fig, ax = plt.subplots(figsize=(9, 4))

ax.scatter(
    results["Fitted_Y"],
    results["Residual"],
    color="#0d9488"
)

ax.axhline(
    0,
    color="gray",
    linestyle="--"
)

ax.set_xlabel("Fitted Values")
ax.set_ylabel("Residuals")
ax.set_title("Residuals vs Fitted Values")
ax.grid(alpha=0.2)

st.pyplot(fig)
plt.close(fig)

st.caption(
    "Patterns in residuals may indicate model "
    "misspecification or unequal error variance."
)

# Educational interpretation
st.subheader("Understanding Your Results")

direction = (
    "positive" if slope > 0
    else "negative" if slope < 0
    else "zero"
)

st.markdown(f"""
#### 1. Regression Coefficient

The estimated slope is **{slope:.4f}**.

A one-percentage-point increase in {independent}
is associated with a **{abs(slope):.4f} percentage-point**
{"increase" if slope > 0 else "decrease" if slope < 0 else "change"}
in predicted {dependent}.

The estimated linear relationship is {direction}.

#### 2. R-squared

The R-squared value is **{model.rsquared:.4f}**.

Approximately **{model.rsquared * 100:.2f}%**
of the sample variation in {dependent} is explained
by the fitted linear regression.

#### 3. Correlation

The Pearson correlation coefficient is
**{correlation:.4f}**.

It measures the direction and strength of the
linear association between the two variables.
""")

st.markdown("#### 4. Hypothesis Testing")

st.latex(r"H_0:\beta_1=0")
st.latex(r"H_1:\beta_1\neq 0")

st.write(f"Estimated p-value: {p_value:.6g}")

if not np.isfinite(p_value):
    st.warning(
        "The p-value is undefined. Statistical "
        "inference is unavailable for this model."
    )
elif p_value < 0.05:
    st.write(
        "Reject the null hypothesis at the 5% "
        "significance level, conditional on the "
        "assumptions of conventional OLS inference."
    )
else:
    st.write(
        "Fail to reject the null hypothesis at "
        "the 5% significance level."
    )

st.warning(
    "Correlation and regression do not establish "
    "causality. Economic time-series data may contain "
    "serial correlation, non-stationarity, omitted "
    "variables and heteroskedasticity. Conventional "
    "OLS significance tests may therefore be unreliable."
)

# Research dataset
st.subheader("Regression Dataset")

export_data = results.rename(columns={
    "X": independent,
    "Y": dependent,
    "Fitted_Y": f"Fitted {dependent}"
}).copy()

export_data.insert(0, "country", country)

st.dataframe(export_data, hide_index=True)

st.download_button(
    "Download Regression Dataset",
    export_data.to_csv(index=False).encode("utf-8"),
    file_name=(
        f"{COUNTRIES[country]}_"
        f"{INDICATORS[dependent]}_on_"
        f"{INDICATORS[independent]}.csv"
    ),
    mime="text/csv"
)

st.caption(
    "Data source: World Bank Open Data. "
    "Regression results calculated using statsmodels."
)

with st.expander("Complete Statistical Output"):
    st.code(model.summary().as_text())

st.divider()

st.markdown(
    "**EconPilot Econometrics Lab — v0.3.0-dev**"
)

st.markdown(
    "[GitHub Repository]"
    "(https://github.com/darshankumarparmar123-blip/econpilot)"
)
