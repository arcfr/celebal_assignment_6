from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when, count

spark = SparkSession.builder \
    .appName("EmployeePreprocessing") \
    .master("local[*]") \
    .getOrCreate()

# Read CSV
df = spark.read.csv(
    "data/IBM_employee_dataset.csv",
    header=True,
    inferSchema=True
)

# Check schema
df.printSchema()

# Select relevant columns
df = df.select(
    "Age",
    "Attrition",
    "Department",
    "Gender",
    "JobRole",
    "MonthlyIncome",
    "OverTime",
    "WorkLifeBalance",
    "YearsAtCompany",
    "Education",
    "BusinessTravel"
)

# Handle datatypes
df = df.withColumn(
    "Age",
    col("Age").cast("integer")
).withColumn(
    "MonthlyIncome",
    col("MonthlyIncome").cast("integer")
)

# Check nulls
nulls = df.select([
    count(
        when(col(c).isNull(), c)
    ).alias(c)
    for c in df.columns
])

nulls.show()

# Transform data
processed_df = df.filter(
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

processed_df.show(10, truncate=False)

# Save as parquet
processed_df.write.mode(
    "overwrite"
).parquet(
    "data/employee_parquet"
)

spark.stop()