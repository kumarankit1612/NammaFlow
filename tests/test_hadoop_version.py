from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("Test")
    .master("local[*]")
    .getOrCreate()
)

print(
    spark.sparkContext._jvm.org.apache.hadoop.util.VersionInfo.getVersion()
)

spark.stop()