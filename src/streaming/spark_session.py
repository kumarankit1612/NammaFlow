from pathlib import Path
from pyspark.sql import SparkSession


def create_spark_session():

    project_root = Path(__file__).resolve().parents[2]

    jars_dir = project_root / "infrastructure" / "jars"

    kafka_jars = [
        str(jars_dir / "spark-sql-kafka-0-10_2.12-3.5.1.jar"),
        str(jars_dir / "spark-token-provider-kafka-0-10_2.12-3.5.1.jar"),
        str(jars_dir / "kafka-clients-3.5.1.jar"),
        str(jars_dir / "commons-pool2-2.11.1.jar")
    ]

    classpath = ";".join(kafka_jars)

    spark = (
        SparkSession.builder
        .appName("NammaFlow")
        .master("local[*]")
        .config("spark.jars", ",".join(kafka_jars))
        .config("spark.driver.extraClassPath", classpath)
        .config("spark.executor.extraClassPath", classpath)
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("ERROR")

    return spark