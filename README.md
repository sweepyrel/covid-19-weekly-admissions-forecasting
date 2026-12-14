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
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
</p>

<p align="center">
  <a href="https://covid-19-weekly-admissions-forecasting.streamlit.app">
    <img src="https://img.shields.io/badge/▶_Live_Demo-Streamlit-FF4B4B?style=for-the-badge"/>
  </a>
</p>

---

## Overview

Hospital admissions can fluctuate over time, making it challenging to anticipate healthcare demand and allocate resources effectively.

This project explores **weekly COVID-19 hospital admissions forecasting** using statistical time series methods and machine learning approaches. Four forecasting models are developed and compared to predict hospital admissions four weeks ahead, and the results are available in an interactive Streamlit app.

**Research Question:** Can statistical and machine learning models improve forecasting performance compared to a simple persistence baseline?

## Results

Model performance was evaluated using a rolling-origin forecasting approach over the final 26 weeks of the modeling period, with a four-week forecast horizon.

| Model | MAE ↓ | MAPE ↓ | Directional Accuracy ↑ |
|:---|---:|---:|---:|
| Persistence Baseline | 7,187 | 42.3% | — |
| ETS (Damped Trend) | 5,466 | **26.5%** | 73.1% |
| Ridge Regression | 5,680 | 36.5% | 73.1% |
| **Ensemble** | **5,348** | 29.5% | **80.8%** |

**Key Result:** The Ensemble achieved the lowest MAE of 5,348, reducing forecasting error by approximately **25.6%** compared to the persistence baseline.

*Note: Directional accuracy was not calculated for the persistence baseline.*

![Model comparison](gambar_1_perbandingan_model.png)

## Key Findings

- **Ensemble Performance:** Achieved the lowest MAE (5,348), outperforming the persistence baseline and both individual models.
- **ETS Performance:** Achieved the lowest MAPE (26.5%), indicating better relative forecasting accuracy.
- **Trend Prediction:** The Ensemble achieved 80.8% directional accuracy, compared to 73.1% for ETS and Ridge Regression.
- **Model Combination:** Combining ETS and Ridge Regression improved MAE, although ETS remained more effective in terms of MAPE.

## Interactive App

The [Streamlit app](https://covid-19-weekly-admissions-forecasting.streamlit.app) lets you:

- Compare model forecasts against actual admissions over the 26-week test period
- View the latest four-week-ahead forecast from each model
- Review the full model comparison table (MAE, MAPE, directional accuracy)

## Dataset

This project uses the [Weekly Hospital Respiratory Data and Metrics](https://www.kaggle.com/datasets/noeyislearning/weekly-hospital-respiratory-data-and-metrics) dataset from Kaggle, which contains weekly COVID-19, Influenza, and RSV hospital admissions.

| Attribute | Details |
|:---|:---|
| Source | Kaggle |
| Geographic Scope | United States (national-level) |
| Data Frequency | Weekly |
| Source Period | August 2020 – November 2024 |
| Modeling Period | August 8, 2020 – April 27, 2024 |
| Modeling Records | 195 weeks |
| Target Variable | COVID-19 Hospital Admissions |

The modeling period ends on April 27, 2024, based on a check of the number of reporting hospitals around that date (see the notebook).

## Methodology

1. **Data Preprocessing:** Converted date variables, sorted weekly observations, and filtered national-level US data.
2. **Exploratory Data Analysis:** Examined COVID-19, Influenza, and RSV admission trends and reporting patterns.
3. **Forecasting Setup:** Selected COVID-19 hospital admissions as the target and established a four-week forecast horizon.
4. **Model Development:** Implemented statistical and machine learning forecasting approaches.
5. **Rolling-Origin Evaluation:** Generated forecasts using only the historical observations available at each forecast origin.
6. **Performance Evaluation:** Compared models using MAE, MAPE, and directional accuracy.

## Forecasting Models

| Model | Category | Approach |
|:---|:---|:---|
| Persistence Baseline | Naive Forecasting | Uses the latest observed value as the forecast. |
| Exponential Smoothing (ETS) | Statistical | Uses an additive damped trend to capture temporal patterns. |
| Ridge Regression | Machine Learning | Uses four lagged observations with log transformation. |
| Ensemble | Model Combination | Averages ETS and Ridge Regression predictions. |

## Evaluation Metrics

- **Mean Absolute Error (MAE):** Average absolute difference between predicted and actual admissions.
- **Mean Absolute Percentage Error (MAPE):** Forecasting error relative to actual values, as a percentage.
- **Directional Accuracy:** How often the model correctly predicts the direction of change in admissions.

## Limitations

- Evaluation covers only the last 26 weeks, so results may not generalize to other periods.
- Directional accuracy is based on 26 forecasts, so a difference of a few percentage points equals one or two weeks.
- The dataset ends in April 2024 (for modeling), so the app's "latest forecast" demonstrates the pipeline rather than a real-time prediction.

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
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white"/>
  <img src="https://img.shields.io/badge/Jupyter_Notebook-F37626?style=flat-square&logo=jupyter&logoColor=white"/>
</p>

## Repository Structure

```text
covid-19-weekly-admissions-forecasting/
├── app.py                              # Streamlit app
├── requirements.txt
├── notebook.ipynb                      # Analysis and modeling
├── covid_national.csv                  # Processed national data
├── backtest.csv                        # Rolling-origin forecasts
├── metrics.csv                         # Model comparison metrics
├── latest_forecast.csv                 # Latest four-week-ahead forecast
├── ets_covid_v1.joblib                 # Saved ETS model
├── ets_covid_v1.json                   # Model metadata
├── gambar_1_perbandingan_model.png     # Model comparison plot
└── README.md
```

## Getting Started

```bash
git clone https://github.com/sweepyrel/covid-19-weekly-admissions-forecasting.git
cd covid-19-weekly-admissions-forecasting
pip install -r requirements.txt
```

**Run the app locally:**

```bash
streamlit run app.py
```

**Explore the analysis:** open `notebook.ipynb` in Jupyter Notebook or Google Colab. The raw dataset is available on [Kaggle](https://www.kaggle.com/datasets/noeyislearning/weekly-hospital-respiratory-data-and-metrics).

## Future Improvements

- Load the saved models in the app for live inference instead of precomputed results.
- Explore additional statistical and machine learning forecasting methods.
- Incorporate external variables that may influence hospital admissions.
- Experiment with prediction intervals and multi-step forecasting.

## Author

**Aurelia Ardhanisa Putri**

Biomedical Engineering Graduate | Machine Learning | Data Analysis

[LinkedIn](https://www.linkedin.com/in/aurelia-ardhanisa-putri-490029256) · [GitHub](https://github.com/sweepyrel)

---

<p align="center">
  <i>Exploring data, building models, and turning insights into meaningful predictions.</i>
</p>
