from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    avg,
    count,
    min,
    max,
    when,
    col
)

spark = (
    SparkSession.builder
    .appName("NammaFlow-Gold")
    .master("local[*]")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")

project_root = Path(__file__).resolve().parents[2]

silver_path = str(
    project_root
    / "data"
    / "silver"
    / "vehicle_events"
)

gold_path = str(
    project_root
    / "data"
    / "gold"
    / "congestion_metrics"
)

df = spark.read.parquet(silver_path)

gold_df = (
    df.groupBy("h3_cell")
      .agg(
          count("*").alias("vehicle_count"),
          avg("speed").alias("avg_speed"),
          min("speed").alias("min_speed"),
          max("speed").alias("max_speed")
      )
)

gold_df = (
    gold_df.withColumn(
        "congestion_status",
        when(
            col("avg_speed") < 20,
            "HEAVY"
        )
        .when(
            col("avg_speed") < 40,
            "MODERATE"
        )
        .otherwise("NORMAL")
    )
)

gold_df.show(truncate=False)

(
    gold_df.write
    .mode("overwrite")
    .parquet(gold_path)
)

print("Gold Layer Created Successfully")

spark.stop()