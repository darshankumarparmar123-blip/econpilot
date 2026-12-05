
import numpy as np
import pandas as pd
import statsmodels.api as sm


def prepare_data(x_rows, y_rows, start_year, end_year):
    """Clean and match economic observations by year."""

    def series(rows, name):
        frame = pd.DataFrame(rows, columns=["year", "value"])

        frame["year"] = pd.to_numeric(
            frame["year"], errors="coerce"
        )

        frame[name] = pd.to_numeric(
            frame["value"], errors="coerce"
        )

        frame = frame[["year", name]].replace(
            [np.inf, -np.inf], np.nan
        )

        frame = frame.dropna()

        return frame[
            frame["year"].between(start_year, end_year)
        ]

    x = series(x_rows, "X")
    y = series(y_rows, "Y")

    if x["year"].duplicated().any() or y["year"].duplicated().any():
        raise ValueError("Duplicate years found in source data.")

    return (
        x.merge(y, on="year", how="inner")
        .sort_values("year")
        .reset_index(drop=True)
    )


def run_regression(data):
    """Estimate simple OLS regression with an intercept."""

    if len(data) < 5:
        raise ValueError(
            "At least five matched annual observations are required."
        )

    if data["X"].nunique() < 2 or data["Y"].nunique() < 2:
        raise ValueError(
            "Both variables must contain variation."
        )

    # Add intercept and estimate OLS
    X = sm.add_constant(
        data[["X"]], has_constant="add"
    )

    model = sm.OLS(
        data["Y"], X, missing="raise"
    ).fit()

    # Calculate confidence intervals
    ci = model.conf_int(alpha=0.05)

    coefficients = pd.DataFrame({
        "Coefficient": model.params,
        "Standard Error": model.bse,
        "t-statistic": model.tvalues,
        "p-value": model.pvalues,
        "95% CI Lower": ci[0],
        "95% CI Upper": ci[1]
    })

    coefficients = coefficients.rename(
        index={
            "const": "Intercept",
            "X": "Slope"
        }
    )

    # Add predictions and residuals
    output = data.copy()
    output["Fitted_Y"] = model.fittedvalues
    output["Residual"] = model.resid

    return model, coefficients, output
