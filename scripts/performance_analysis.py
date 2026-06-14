from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder \
    .appName("PerformanceAnalysis") \
    .master("local[*]") \
    .getOrCreate()

# Read CSV
df = spark.read.csv(
    "data/IBM_employee_dataset.csv",
    header=True,
    inferSchema=True
)

# Lazy evaluation
lazy_df = df.filter(
    col("Age") > 30
).select(
    "Age",
    "Department",
    "MonthlyIncome"
)

lazy_df.explain(True)
lazy_df.show(10, truncate=False)

# Wide transformation (shuffle)
department_salary = df.groupBy(
    "Department"
).avg(
    "MonthlyIncome"
)

department_salary.explain(True)
department_salary.show(truncate=False)

# Predicate pushdown with parquet
parquet_df = spark.read.parquet(
    "data/employee_parquet"
)

filtered_df = parquet_df.filter(
    col("Department") == "Sales"
)

filtered_df.explain(True)
filtered_df.show(10, truncate=False)

spark.stop()