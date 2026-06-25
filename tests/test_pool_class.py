from src.streaming.spark_session import create_spark_session

spark = create_spark_session()

jvm = spark.sparkContext._jvm

try:
    jvm.java.lang.Class.forName(
        "org.apache.commons.pool2.impl.GenericKeyedObjectPoolConfig"
    )

    print("POOL CLASS FOUND")

except Exception as e:
    print("POOL CLASS MISSING")
    print(e)

spark.stop()