
# 📊 EconPilot

![Status](https://img.shields.io/badge/Status-Live-brightgreen)
![Version](https://img.shields.io/badge/Version-0.1.0-blue)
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

- Live World Bank API integration
- Support for 10 countries
- GDP growth, inflation, and unemployment analysis
- Historical data from 2000 to 2024, where available
- Interactive country and indicator selection
- Custom year range filtering
- Automatic missing-value removal
- Summary statistics
- Economic trend visualization
- Downloadable CSV datasets
- Free publicly accessible web dashboard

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

- [x] World Bank data integration
- [x] Economic data preprocessing
- [x] Interactive dashboard
- [x] Summary statistics
- [x] CSV dataset export
- [x] Public application deployment
- [ ] Cross-country comparative analysis
- [ ] Correlation and regression analysis
- [ ] Python and R educational notebooks
- [ ] AI-assisted economic interpretation
- [ ] Automated testing
- [ ] Expanded country and indicator coverage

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
