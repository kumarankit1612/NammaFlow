from src.streaming.spark_session import create_spark_session

spark = create_spark_session()

print("\n===== SPARK JARS =====")

for jar in spark.sparkContext._jsc.sc().listJars():
    print(jar)

print("======================")

spark.stop()