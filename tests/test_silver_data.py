from pathlib import Path

from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("CheckSilver")
    .master("local[*]")
    .getOrCreate()
)

project_root = Path(__file__).resolve().parents[1]

silver_path = str(
    project_root
    / "data"
    / "silver"
    / "vehicle_events"
)

print(f"Silver Path = {silver_path}")

df = spark.read.parquet(silver_path)

df.select(
    "vehicle_id",
    "speed",
    "h3_cell"
).show(5, False)

spark.stop()