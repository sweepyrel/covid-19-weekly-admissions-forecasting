# COVID-19 Weekly Hospital Admissions Forecasting

<p align="center">
  <strong>Forecasting hospital admissions to support better healthcare resource planning.</strong>
</p>

<p align="center">
  Time Series Forecasting · Machine Learning · Data Analysis
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white"/>
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white"/>
  <img src="https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white"/>
  <img src="https://img.shields.io/badge/Statsmodels-3A6EA5?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Jupyter_Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white"/>
</p>

---

## Overview

Hospital admissions can fluctuate over time, making it challenging to anticipate healthcare demand and allocate resources effectively.

This project explores **weekly COVID-19 hospital admissions forecasting** using statistical time series methods and machine learning approaches.

Four forecasting models are developed and compared to predict hospital admissions four weeks ahead.

**Research Question:**

Can statistical and machine learning models improve forecasting performance compared to a simple persistence baseline?

## Results

Model performance was evaluated using a rolling-origin forecasting approach over the final 26 weeks of the modeling period, with a four-week forecast horizon.

| Model | MAE ↓ | MAPE ↓ | Directional Accuracy ↑ |
|:---|---:|---:|---:|
| Persistence Baseline | 7,187 | 42.3% | — |
| ETS (Damped Trend) | 5,466 | **26.5%** | 73.1% |
| Ridge Regression | 5,680 | 36.5% | 73.1% |
| **Ensemble** | **5,348** | 29.5% | **80.8%** |

**Key Result:** The Ensemble achieved the lowest MAE of 5,348, reducing forecasting error by approximately **25.6%** compared to the persistence baseline.

ETS achieved the lowest MAPE, while the Ensemble achieved the highest directional accuracy.

*Note: Directional accuracy was not calculated for the persistence baseline.*

## Key Findings

- **Ensemble Performance:** Achieved the lowest MAE (5,348), outperforming the persistence baseline and both individual models.
- **ETS Performance:** Achieved the lowest MAPE (26.5%), indicating better relative forecasting accuracy.
- **Trend Prediction:** The Ensemble achieved 80.8% directional accuracy, compared to 73.1% for ETS and Ridge Regression.
- **Model Combination:** Combining ETS and Ridge Regression improved MAE, although ETS remained more effective in terms of MAPE.

## Dataset

This project uses the [Weekly Hospital Respiratory Data and Metrics](https://www.kaggle.com/datasets/noeyislearning/weekly-hospital-respiratory-data-and-metrics) dataset from Kaggle.

The dataset contains weekly hospital respiratory data, including:

- COVID-19 hospital admissions
- Influenza hospital admissions
- RSV hospital admissions

**Dataset Information**

| Attribute | Details |
|:---|:---|
| Source | Kaggle |
| Geographic Scope | United States (national-level) |
| Data Frequency | Weekly |
| Source Period | August 2020 – November 2024 |
| Modeling Period | August 8, 2020 – April 27, 2024 |
| Modeling Records | 195 weeks |
| Target Variable | COVID-19 Hospital Admissions |

## Methodology

The project follows a structured forecasting workflow:

1. **Data Preprocessing** — Converted date variables, sorted weekly observations, and filtered national-level US data.
2. **Exploratory Data Analysis** — Examined COVID-19, Influenza, and RSV admission trends and reporting patterns.
3. **Forecasting Setup** — Selected COVID-19 hospital admissions as the target variable and established a four-week forecast horizon.
4. **Model Development** — Implemented statistical and machine learning forecasting approaches.
5. **Rolling-Origin Evaluation** — Generated forecasts using historical observations available at each forecast origin.
6. **Performance Evaluation** — Compared models using MAE, MAPE, and directional accuracy.

## Forecasting Models

| Model | Category | Approach |
|:---|:---|:---|
| Persistence Baseline | Naive Forecasting | Uses the latest observed value as the forecast. |
| Exponential Smoothing (ETS) | Statistical | Uses an additive damped trend to capture temporal patterns. |
| Ridge Regression | Machine Learning | Uses four lagged observations with log transformation. |
| Ensemble | Model Combination | Averages ETS and Ridge Regression predictions. |

## Evaluation Metrics

Three evaluation metrics were used to assess forecasting performance:

- **Mean Absolute Error (MAE):** Measures the average absolute difference between predicted and actual admissions.
- **Mean Absolute Percentage Error (MAPE):** Measures forecasting error relative to actual values, expressed as a percentage.
- **Directional Accuracy:** Measures how often the model correctly predicts the direction of change in hospital admissions.

## Tech Stack

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white"/>
  <img src="https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white"/>
  <img src="https://img.shields.io/badge/Matplotlib-11557C?style=flat-square"/>
  <img src="https://img.shields.io/badge/Seaborn-4C72B0?style=flat-square"/>
  <img src="https://img.shields.io/badge/Scikit--Learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white"/>
  <img src="https://img.shields.io/badge/Statsmodels-3A6EA5?style=flat-square"/>
  <img src="https://img.shields.io/badge/Joblib-444444?style=flat-square"/>
  <img src="https://img.shields.io/badge/Jupyter_Notebook-F37626?style=flat-square&logo=jupyter&logoColor=white"/>
</p>

## Repository Structure

```text
covid-19-weekly-admissions-forecasting/
│
├── data/
│   └── raw/
│
├── notebooks/
│   └── covid_admissions_forecasting.ipynb
│
├── src/
│   ├── preprocessing.py
│   ├── forecasting.py
│   └── evaluation.py
│
├── models/
│   ├── ets_covid_v1.joblib
│   └── ets_covid_v1.json
│
├── results/
│   └── gambar_1_perbandingan_model.png
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/sweepyrel/covid-19-weekly-admissions-forecasting.git
```

### 2. Navigate to the Project Directory

```bash
cd covid-19-weekly-admissions-forecasting
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Prepare the Dataset

Download the dataset from [Kaggle](https://www.kaggle.com/datasets/noeyislearning/weekly-hospital-respiratory-data-and-metrics) and place the required CSV file inside the `data/raw/` directory.

### 5. Run the Notebook

Open the following notebook using Jupyter Notebook or Google Colab:

```text
notebooks/covid_admissions_forecasting.ipynb
```

## Future Improvements

- Explore additional statistical and machine learning forecasting methods.
- Incorporate external variables that may influence hospital admissions.
- Experiment with prediction intervals and multi-step forecasting.
- Develop an interactive dashboard for forecasting visualization.

## Author

**Aurelia Ardhanisa Putri**

Biomedical Engineering Graduate | Machine Learning | Data Analysis

[LinkedIn](https://www.linkedin.com/in/aurelia-ardhanisa-putri-490029256) · [GitHub](https://github.com/sweepyrel)

---

<p align="center">
  <i>Exploring data, building models, and turning insights into meaningful predictions.</i>
</p>
