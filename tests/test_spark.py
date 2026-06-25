from src.streaming.spark_session import (
    create_spark_session
)

spark = create_spark_session()

print(
    f"Spark Version: {spark.version}"
)

spark.stop()