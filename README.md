# Arcada – Big Data Analytics

Coursework and projects from my Big Data Analytics studies at Arcada University of Applied Sciences (Helsinki).
Each project lives in its own folder in this repository. This page is the index.

| Project | What it does | Tools |
|---|---|---|
| [time-series-forecast-benchmark](time-series-forecast-benchmark/) | Evaluate a forecast: can ML predict Apple's next-day close better than "tomorrow = today"? Walk-forward validation against naive baselines, plus a report for a manager. | Python, scikit-learn, XGBoost, CatBoost |
| [DemandCast-End-to-End-Time-Series-Forecasting](DemandCast-End-to-End-Time-Series-Forecasting/) | Weekly product demand forecasting, staged from a naive forecast to Ridge, gradient boosting and LSTM, with leakage tests and walk-forward folds. | Python, scikit-learn, CatBoost, PyTorch, pytest |
| [ml-regression-classification](ml-regression-classification/) | Machine learning homework: regression, classification, normalization, Kernel PCA and K-means on four datasets. | Python, scikit-learn, Jupyter |
| [titanic-ml-app](titanic-ml-app/) | End-to-end ML app: train a model, track runs, serve predictions in a web UI, ship containers with CI/CD. | Python, scikit-learn, MLflow, Gradio, Streamlit, Docker |
| [air-quality-data-audit](air-quality-data-audit/) | Data quality audit of UCI air quality records: sentinel codes, unit mix-ups, duplicates, and why two report drafts disagreed. | Python, pandas, SQL |
| [arctic-outdoor-powerbi](arctic-outdoor-powerbi/) | Power BI assignment: clean a raw ERP sales export and build a 6-page interactive report (seasonality, country and product rankings, customer mix, margin by month, management dashboard). | Excel, Power BI, DAX, PBIP/TMDL, pandas |

## Themes

**Forecasting done honestly:** every model is measured against a simple baseline, with chronological splits only.

**Data quality first:** auditing and cleaning data before drawing conclusions.

**From notebook to product:** taking a model all the way to a deployed app.
