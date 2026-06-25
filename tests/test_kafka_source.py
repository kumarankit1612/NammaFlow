from src.streaming.spark_session import create_spark_session

spark = create_spark_session()

try:

    df = (
        spark.readStream
        .format("kafka")
        .option(
            "kafka.bootstrap.servers",
            "localhost:9092"
        )
        .option(
            "subscribe",
            "vehicle_events"
        )
        .load()
    )

    print("KAFKA SOURCE CREATED SUCCESSFULLY")

except Exception as e:

    print("FAILED")

    print(type(e))

    print(e)

spark.stop()