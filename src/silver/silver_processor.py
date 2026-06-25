from pathlib import Path

import h3

from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col,
    udf
)
from pyspark.sql.types import StringType
import os

PYTHON_PATH = r"C:\Users\Ankit\PycharmProjects\NammaFlow\.venv22\Scripts\python.exe"

os.environ["PYSPARK_PYTHON"] = PYTHON_PATH
os.environ["PYSPARK_DRIVER_PYTHON"] = PYTHON_PATH


# ------------------------------------------------
# Spark Session
# ------------------------------------------------

spark = (
    SparkSession.builder
    .appName("NammaFlow-Silver")
    .master("local[*]")
    .config("spark.pyspark.python", PYTHON_PATH)
    .config("spark.pyspark.driver.python", PYTHON_PATH)
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")


# ------------------------------------------------
# Paths
# ------------------------------------------------

project_root = Path(__file__).resolve().parents[2]

bronze_path = str(
    project_root
    / "data"
    / "bronze"
    / "vehicle_events"
)

silver_path = str(
    project_root
    / "data"
    / "silver"
    / "vehicle_events"
)


# ------------------------------------------------
# Read Bronze
# ------------------------------------------------

df = spark.read.parquet(bronze_path)

print(f"Bronze Count = {df.count()}")


# ------------------------------------------------
# Data Quality
# ------------------------------------------------

df = (
    df
    .filter(col("latitude").isNotNull())
    .filter(col("longitude").isNotNull())
    .filter(col("speed") >= 0)
    .filter(col("speed") <= 150)
)

print(f"After DQ Count = {df.count()}")


# ------------------------------------------------
# H3 UDF
# ------------------------------------------------

def latlon_to_h3(lat, lon):

    return h3.latlng_to_cell(
        lat,
        lon,
        8
    )


h3_udf = udf(
    latlon_to_h3,
    StringType()
)


df = (
    df
    .withColumn(
        "h3_cell",
        h3_udf(
            col("latitude"),
            col("longitude")
        )
    )
)


# ------------------------------------------------
# Write Silver
# ------------------------------------------------

(
    df.write
    .mode("overwrite")
    .partitionBy(
        "year",
        "month",
        "day"
    )
    .parquet(silver_path)
)

print("Silver Layer Created Successfully")

spark.stop()