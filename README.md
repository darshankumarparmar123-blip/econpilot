
# 📊 EconPilot

![Status](https://img.shields.io/badge/Status-Live-brightgreen)
![Version](https://img.shields.io/badge/Version-0.2.0-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)

An open-source economic intelligence toolkit that makes
economic data analysis accessible to students, researchers,
and educators.

[![Launch EconPilot](https://img.shields.io/badge/Launch-Live%20Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://econpilot-2mme2urrsztah9xmfsptor.streamlit.app/)

## Dashboard Preview

![EconPilot Dashboard](dashboard.png)

## About EconPilot

EconPilot is a student-led open-source project designed to
bridge the gap between economic theory and practical data
analysis.

It simplifies the process of collecting, cleaning,
visualizing, and downloading economic data without
requiring users to have programming experience.

The project has a particular interest in developing
economies and accessible economics education.

## Current Features

### Econometrics Lab (v0.3.0)

- Interactive Ordinary Least Squares regression
- Pearson correlation analysis
- R-squared and adjusted R-squared
- Regression coefficients and standard errors
- Statistical significance testing
- 95% confidence intervals
- Scatter plots and fitted regression lines
- Residual analysis
- Rule-based educational interpretations
- Downloadable regression datasets
- Independent numerical validation using SciPy

The Econometrics Lab is intended for introductory
education and exploratory economic analysis.
Regression results should not be interpreted as
causal estimates without appropriate research design.


### Comparative Economics (v0.2.0)

- Single-country and multi-country analysis modes
- Simultaneous comparison of multiple economies
- Comparative economic trend visualizations
- Country-level descriptive statistics
- Standard deviation and observation counts
- Latest available economic observations
- Combined CSV dataset exports
- Individual country error handling


## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Pandas | Data processing |
| Streamlit | Interactive web application |
| World Bank API | Economic data |
| GitHub | Version control and collaboration |

## Getting Started

### Online

Access the application directly:

https://econpilot-2mme2urrsztah9xmfsptor.streamlit.app/

No installation or programming knowledge is required.

### Local Installation

Clone the repository:

    git clone https://github.com/darshankumarparmar123-blip/econpilot.git

Navigate into the project:

    cd econpilot

Install dependencies:

    python -m pip install -r requirements.txt

Launch the dashboard:

    python -m streamlit run app.py

## Project Structure

    econpilot/
    ├── app.py
    ├── world_bank.py
    ├── requirements.txt
    ├── dashboard.png
    ├── README.md
    ├── LICENSE
    └── .gitignore

## Development Roadmap


## Development Roadmap

### v0.1.0 — Initial Public Release

- [x] World Bank API integration
- [x] Economic data preprocessing
- [x] Interactive dashboard
- [x] Summary statistics
- [x] CSV dataset export
- [x] Public application deployment

### v0.2.0 — Comparative Economics

- [x] Multi-country selection
- [x] Comparative economic visualization
- [x] Country-level descriptive statistics
- [x] Combined dataset exports
- [x] Missing-data and API error handling
- [x] Manual testing

### v0.3.0 — Econometrics Lab

- [ ] Correlation analysis
- [ ] Ordinary Least Squares (OLS) regression
- [ ] Regression coefficients and standard errors
- [ ] R-squared and p-values
- [ ] Regression scatter plots
- [ ] Educational statistical interpretation

### Future Development

- [ ] AI-assisted economic interpretation
- [ ] Python and R educational notebooks
- [ ] Automated testing
- [ ] Expanded country and indicator coverage
- [ ] Improved research documentation


## Data Source

Economic data is retrieved from the World Bank Open Data API.

https://data.worldbank.org/

Data availability varies by country, indicator, and year.
Historical values may be revised by the original provider.

## Responsible AI

Future AI integration will focus on explaining economic
trends, supporting econometric analysis, and improving
accessibility while prioritizing transparency, accuracy,
and human verification.

AI-assisted features are planned and are not yet implemented.

## Contributing

Contributions, feedback, bug reports, and feature suggestions
are welcome.

Use GitHub Issues to report problems or suggest improvements.

## Development Status

EconPilot is an early-stage educational project.
Its first functional dashboard has been deployed and
manually tested by the maintainer.

The project is not intended to provide financial advice
or replace professional economic research.

## License

This project is licensed under the MIT License.

## Maintainer

Developed by an economics undergraduate interested in
econometrics, artificial intelligence, data analytics,
and open-source software.

---

Making economic research more accessible through open source.
