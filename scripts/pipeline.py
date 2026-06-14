from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when

spark = SparkSession.builder \
    .appName("Pipeline") \
    .master("local[*]") \
    .getOrCreate()

pipeline_df = spark.read.csv(
    "data/IBM_employee_dataset.csv",
    header=True,
    inferSchema=True
).select(
    "Age",
    "Department",
    "MonthlyIncome",
    "Attrition"
).filter(
    col("Age") > 30
).withColumnRenamed(
    "MonthlyIncome",
    "Salary"
).withColumn(
    "IncomeLevel",
    when(
        col("Salary") > 10000,
        "High"
    ).otherwise("Low")
)

pipeline_df.show(10, truncate=False)

pipeline_df.write.mode(
    "overwrite"
).csv(
    "output/processed_csv",
    header=True
)

pipeline_df.write.mode(
    "overwrite"
).parquet(
    "output/processed_parquet"
)

spark.stop()