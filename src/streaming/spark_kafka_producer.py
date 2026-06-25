from src.streaming.spark_session import (
    create_spark_session
)

spark = create_spark_session()

df = (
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
        "earliest"
    )
    .load()
)

query = (
    df.selectExpr(
        "CAST(value AS STRING)"
    )
    .writeStream
    .format("console")
    .outputMode("append")
    .start()
)

query.awaitTermination()