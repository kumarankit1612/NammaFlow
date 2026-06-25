from pathlib import Path

from pyspark.sql.functions import (
    col,
    from_json,
    year,
    month,
    dayofmonth,
    to_timestamp
)

from pyspark.sql.types import (
    StructType,
    StructField,
    StringType,
    DoubleType,
    IntegerType
)

from src.streaming.spark_session import (
    create_spark_session
)

spark = create_spark_session()

# -----------------------------------------
# Schema Definition
# -----------------------------------------

vehicle_schema = StructType([
    StructField("event_id", StringType(), True),
    StructField("vehicle_id", StringType(), True),
    StructField("vehicle_type", StringType(), True),
    StructField("latitude", DoubleType(), True),
    StructField("longitude", DoubleType(), True),
    StructField("speed", IntegerType(), True),
    StructField("route_id", StringType(), True),
    StructField("event_timestamp", StringType(), True)
])

# -----------------------------------------
# Read Kafka Stream
# -----------------------------------------

kafka_df = (
    spark.readStream
    .format("kafka")
    .option(
        "kafka.bootstrap.servers",
        "localhost:9092"
    )
    .option(
        "subscribe",
        "vehicle_events_v2"
    )
    .option(
        "startingOffsets",
        "latest"
    )
    .load()
)

# -----------------------------------------
# Parse JSON
# -----------------------------------------

parsed_df = (
    kafka_df
    .selectExpr(
        "CAST(value AS STRING) as json_value"
    )
    .select(
        from_json(
            col("json_value"),
            vehicle_schema
        ).alias("data")
    )
    .select("data.*")
)

# -----------------------------------------
# Timestamp Handling
# -----------------------------------------

parsed_df = (
    parsed_df
    .withColumn(
        "event_ts",
        to_timestamp("event_timestamp")
    )
    .withColumn(
        "year",
        year("event_ts")
    )
    .withColumn(
        "month",
        month("event_ts")
    )
    .withColumn(
        "day",
        dayofmonth("event_ts")
    )
)

# -----------------------------------------
# Paths
# -----------------------------------------

project_root = Path(__file__).resolve().parents[2]

bronze_path = str(
    project_root
    / "data"
    / "bronze"
    / "vehicle_events"
)

checkpoint_path = str(
    project_root
    / "checkpoints"
    / "bronze_vehicle_events"
)

# -----------------------------------------
# Write Stream
# -----------------------------------------

query = (
    parsed_df.writeStream
    .format("parquet")
    .outputMode("append")
    .option(
        "checkpointLocation",
        checkpoint_path
    )
    .partitionBy(
        "year",
        "month",
        "day"
    )
    .start(bronze_path)
)

query.awaitTermination()