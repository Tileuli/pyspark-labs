from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Lab1") \
    .master("local[*]") \
    .getOrCreate()

data = [("Magzhan", 22), ("Aizhan", 21), ("Dastan", 19)]
df = spark.createDataFrame(data, ["name", "age"])

df.show()

spark.stop()