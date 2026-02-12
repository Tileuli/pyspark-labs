from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Lab0") \
    .master("local[*]") \
    .getOrCreate()

print(spark)

spark.stop()
