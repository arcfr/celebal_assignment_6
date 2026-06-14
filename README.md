# PySpark Employee Data Processing (IBM Dataset)

## Overview
This project demonstrates core Apache Spark concepts using the IBM Employee dataset. It focuses on data ingestion, preprocessing, transformations, performance optimization, and file format handling using PySpark.

## Dataset
IBM Employee Attrition Dataset  
https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset

## Tech Stack
Python, PySpark, Spark SQL

## Project Structure

- `data/` → Raw dataset and generated Parquet outputs  
- `data/employee_parquet/` → Parquet version of dataset for optimized reads  
- `IBM_employee_dataset.csv` → Original input dataset  

- `output/` → Final processed outputs from Spark pipelines  
- `output/processed_csv/` → Transformed dataset saved in CSV format  
- `output/processed_parquet/` → Transformed dataset saved in Parquet format  
- `output/results+theory.docx` → Report containing results and explanations  

- `scripts/` → PySpark implementation files  
- `definition_and_preprocessing.py` → Data ingestion, schema handling, preprocessing  
- `performance_analysis.py` → Lazy evaluation, DAG, shuffle, and optimization analysis  
- `pipeline.py` → End-to-end ETL pipeline (read → transform → write)

## Author
Archit Sahay