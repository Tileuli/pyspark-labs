from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum as _sum

spark = SparkSession.builder \
    .appName("Lab6") \
    .master("local[*]") \
    .getOrCreate()

df = spark.read.csv("people.csv", header=True, inferSchema=True)

print("DataFrame contents:")
df.show()

print("DataFrame schema:")
df.printSchema()

print("Null value count per column:")
df.select([_sum(col(c).isNull().cast("int")).alias(c) for c in df.columns]).show()

spark.stop()