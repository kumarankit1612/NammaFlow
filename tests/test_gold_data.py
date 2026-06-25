from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("Gold Check")
    .getOrCreate()
)

df = spark.read.parquet(
    "data/gold/congestion_metrics"
)

df.show(
    100,
    truncate=False
)

spark.stop()