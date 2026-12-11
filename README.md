# Predicting Monsoon Rainfall and Flood-Risk Months in Pakistan

**Course:** Data Science Tools and Techniques\
**Group:** 26K8009 Ifra Bint E Khalid \| 26K8018 Maaz Mirza \| 26K8047
Omer Mallick

## Project Overview

This project explores historical monthly rainfall and temperature
records for Pakistan from 1901 to 2016. It uses exploratory data
analysis and machine-learning models to study rainfall patterns,
estimate monthly rainfall, and identify unusually wet months.

The project has two modelling tasks:

-   **Regression:** Predict monthly rainfall amounts.
-   **Classification:** Identify months with unusually high rainfall
    using a month-specific 90th-percentile threshold calculated from the
    training data.

**Important:** The classification target is a high-rainfall indicator
that may be relevant to flood-risk analysis. It is not a record of
observed floods and does not predict confirmed floods or provide
operational flood warnings.

## Project Workflow

1.  Load the rainfall and temperature datasets.
2.  Inspect dataset structure, data types, summary statistics, and date
    coverage.
3.  Clean column names, remove duplicates, convert data types,
    standardize month names, and handle invalid or missing records.
4.  Merge the datasets using `Year` and `Month`.
5.  Explore rainfall and temperature patterns through visualizations and
    summary statistics.
6.  Create calendar, monsoon, and historical rainfall features.
7.  Split the data chronologically into training and testing sets.
8.  Train and evaluate regression models.
9.  Create high-rainfall labels and train classification models.
10. Compare model performance, inspect feature importance, and discuss
    limitations.

## Repository Contents

Place the following files in the same project directory:

``` text
Pakistan-Monsoon-Rainfall-Project/
├── Pakistan_Monsoon_Rainfall_Project_Cleaned.ipynb
├── Rainfall_1901_2016_PAK.csv
├── Tempreture_1901_2016_Pakistan.csv
└── README.md
```

The notebook expects the CSV filenames exactly as shown above. In
particular, the temperature filename uses the spelling `Tempreture`.

## Datasets

The notebook reads two CSV files:

  -------------------------------------------------------------------------
  File                                  Description
  ------------------------------------- -----------------------------------
  `Rainfall_1901_2016_PAK.csv`          Monthly rainfall records for
                                        Pakistan
                                        
  `Tempreture_1901_2016_Pakistan.csv`   Monthly temperature records for
                                        Pakistan


  -------------------------------------------------------------------------

The intended coverage is 1901--2016. The notebook checks the actual date
coverage and data quality after loading the files.

## Exploratory Data Analysis

The notebook investigates:

-   Average rainfall by calendar month.
-   Annual total rainfall trends.
-   Monthly rainfall distributions.
-   Differences between monsoon and non-monsoon months.
-   Annual average temperature trends.
-   Correlations between rainfall, temperature, month, and year.
-   Months with the highest recorded rainfall.
-   Potential rainfall outliers using the Interquartile Range (IQR)
    method.

July, August, and September are treated as the monsoon months for this
project. Unusually high rainfall observations are inspected rather than
automatically removed, since they may represent genuine extreme events.

## Feature Engineering

The modelling dataset includes the following input features:

-   `Year`
-   `Month_Number`
-   `Temperature_C`
-   `Is_Monsoon`
-   `Rainfall_Lag_1` --- rainfall in the previous month.
-   `Rainfall_Lag_3` --- rainfall three months earlier.
-   `Rainfall_Lag_12` --- rainfall in the same month of the previous
    year.
-   `Rainfall_Rolling_3` --- average rainfall over the previous three
    months, excluding the current month.

The first 12 rows are removed after creating lag features because the
required historical values are not available for those rows.

## Machine-Learning Models

### Regression

The notebook compares:

-   Linear Regression
-   Random Forest Regressor
-   Gradient Boosting Regressor

Models are evaluated using:

-   **MAE:** Mean Absolute Error
-   **RMSE:** Root Mean Squared Error
-   **R²:** Coefficient of determination

The model with the lowest RMSE is selected for the
actual-versus-predicted rainfall plot.

### Classification

A month is labelled as **high rainfall** when its rainfall is above the
90th percentile for that calendar month. The thresholds are calculated
from the training period only.

The notebook compares:

-   Logistic Regression
-   Random Forest Classifier
-   Gradient Boosting Classifier

Classification performance is evaluated using:

-   Accuracy
-   Precision
-   Recall
-   F1-score
-   ROC-AUC, when both classes are present in the test data

The classifier with the highest recall is selected for the
classification report and confusion matrix. Recall is considered because
identifying high-rainfall months is an important objective of this
classification task.

## Train/Test Strategy

The data is split chronologically:

-   The earlier 80% of observations are used for training.
-   The most recent 20% are used for testing.

A time-based split is used instead of a random split to preserve the
order of historical observations and provide a more realistic evaluation
on later data.


# Pakistan Monsoon Rainfall Prediction Dashboard

## What is included
- `app.py`: a simple Streamlit dashboard.

## Models used
1. Random Forest Regressor — predicts monthly rainfall in millimetres.
2. Logistic Regression — predicts Normal rainfall or High rainfall.

These are the two best-selected models recorded in the uploaded notebook (regression selected by lowest RMSE; classification selected by highest recall).

## How to run
1. Open the updated notebook and run it from the beginning through the final **Export models** cell.
2. Confirm that `rainfall_models.joblib` is created.
3. Put `rainfall_models.joblib` in the same folder as `app.py`.
4. Open a terminal in that folder and run:

   ```bash
   pip install -r requirements.txt
   streamlit run app.py
   ```

## Scope and Limitations

-   The datasets contain national-level monthly records and do not
    represent variation between individual districts.
-   The datasets do not contain verified flood-event labels, river
    levels, river discharge, soil saturation, drainage information, or
    flood-damage records.
-   A high-rainfall month does not necessarily result in flooding.
    Flooding also depends on local geography, river conditions, land
    use, drainage, and other factors.
-   The current regression and classification features include the
    temperature recorded for the month being modelled. For a real
    forecast made before that month begins, this value would need to be
    forecast or otherwise available in advance.
-   The 90th-percentile threshold is a project-defined statistical
    threshold, not an official NDMA warning threshold.
-   Models trained on historical data may not capture future changes in
    climate, land use, or other conditions.

For these reasons, the results should be interpreted as a historical
machine-learning study rather than an operational forecasting or
flood-warning system.

## Future Improvements

Possible extensions include:

-   Adding district-level rainfall observations.
-   Including river discharge and streamflow data.
-   Incorporating soil moisture and topographical information.
-   Adding verified historical flood-event records.
-   Using weather forecasts or features available before the target
    month.
-   Evaluating the models across different time periods and geographic
    regions.

## References

1.  Usmani, Z. *Rainfall in Pakistan* \[Dataset\]. Kaggle:
    https://www.kaggle.com/zusmani/rainfall-in-pakistan
2.  Open Data Pakistan, *Rainfall in Pakistan*:
    https://opendata.com.pk/dataset/rainfall-in-pakistan
3.  *Enhancing Flood Resilience: Streamflow Forecasting and Inundation
    Modeling in Pakistan*. Engineering Proceedings, 56(1), 315 (2023):
    https://www2.mdpi.com/2673-4591/56/1/315
4.  World Weather Attribution (2022), *Climate change likely increased
    extreme monsoon rainfall, flooding highly vulnerable communities in
    Pakistan*. Carbon Brief summary:
    https://carbonbrief.org/climate-change-likely-increased-extreme-rainfall-that-led-to-pakistan-flooding
5.  NDMA, Government of Pakistan, *Situation Report, 25 September 2022*.
6.  FAO (2022), *Rapid geospatial flood impact assessment in Pakistan,
    2022*: https://doi.org/10.4060/cc2873en
7.  UN OCHA ReliefWeb, *Pakistan: Floods, Jul 2022*:
    https://reliefweb.int/disaster/fl-2022-000254-pak
8.  Pedregosa, F. et al. (2011). Scikit-learn: Machine Learning in
    Python. *Journal of Machine Learning Research*, 12, 2825--2830.
9.  Chen, T. & Guestrin, C. (2016). XGBoost: A Scalable Tree Boosting
    System. *Proceedings of KDD 2016*.
10. Breiman, L. (2001). Random Forests. *Machine Learning*, 45(1),
    5--32.
