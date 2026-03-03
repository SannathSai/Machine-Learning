# Students Worldwide – Scalable Data Engineering & ML Pipeline

## Overview
This repository contains a complete end-to-end data engineering and machine learning pipeline built using **PySpark** and **Tableau**.  
It demonstrates scalable data ingestion, distributed processing, exploratory analytics, and multi-class machine learning under realistic hardware constraints.

The project emphasises **stability, scalability, and interpretability** over brute-force computation.

---

## Repository Structure
```
config/        -> Spark & Tableau configuration files  
data/          -> Dataset schema and sample data  
scripts/       -> Environment setup and execution scripts  
tests/         -> Lightweight pipeline tests  
notebooks/     -> Exploratory analysis and ML notebooks  
```
---

## Technologies Used
- PySpark (Distributed Data Processing & MLlib)
- Python 3.10
- Apache Spark 3.5
- Tableau Desktop
- Pandas, NumPy, Matplotlib

---

## Machine Learning Models
- Logistic Regression (baseline)
- Naive Bayes (probabilistic)
- Multilayer Perceptron (non-linear)

All models support **multi-class classification** and are trained on sampled data to ensure stable execution.

---

## Dashboards (Tableau)
1. Data Quality & Pipeline Monitoring  
2. Model Performance & Feature Insights  
3. Business Insights & Recommendations  
4. Scalability & Cost Analysis  

---

## How to Run
### Local (Conda)
```bash
conda env create -f environment.yml
conda activate students-worldwide-pyspark
```

### Docker
```bash
docker build -t students-worldwide-pyspark .
docker run -it students-worldwide-pyspark
```

---

## Testing
```bash
pytest tests/
```

---

## Notes
- Large datasets are excluded from version control.
- Sample data and schema definitions are provided for reproducibility.
- Tree-based models were intentionally avoided due to high-cardinality categorical features.

---