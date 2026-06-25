from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("KafkaClassTest")
    .master("local[*]")
    .getOrCreate()
)

jvm = spark.sparkContext._jvm

try:
    jvm.java.lang.Class.forName(
        "org.apache.spark.sql.kafka010.KafkaSourceProvider"
    )

    print("Kafka Class Found")

except Exception as e:
    print("Kafka Class Missing")
    print(e)

spark.stop()