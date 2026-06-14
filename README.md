# PySpark Employee Data Processing (IBM Dataset)

## Overview
This project demonstrates Apache Spark concepts using the IBM Employee dataset, focusing on data preprocessing, transformations, performance optimization, and file format handling.

## Dataset
IBM Employee Dataset (`IBM_employee_dataset.csv`)

## Tech Stack
Python, PySpark, Spark SQL

## Project Structure

- `data/` → Raw dataset and generated Parquet files from preprocessing  
- `data/employee_parquet/` → Parquet version of IBM dataset for optimized reads  
- `IBM_employee_dataset.csv` → Original employee dataset  

- `output/` → Final processed outputs from Spark pipelines  
- `output/processed_csv/` → Transformed data saved in CSV format  
- `output/processed_parquet/` → Transformed data saved in Parquet format  
- `output/results+theory.docx` → Report containing outputs and explanations  

- `scripts/` → PySpark implementation files  
- `definition_and_preprocessing.py` → Data loading, schema handling, preprocessing steps  
- `performance_analysis.py` → Lazy evaluation, DAG, shuffle, and optimization analysis  
- `pipeline.py` → End-to-end ETL pipeline (read → transform → write)

## Author
Archit Sahay