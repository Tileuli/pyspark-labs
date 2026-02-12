from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Lab7") \
    .master("local[*]") \
    .getOrCreate()

df = spark.read.csv("people.csv", header=True, inferSchema=True)

print("Original DataFrame with nulls:")
df.show()

df_cleaned = df.dropna()

print("Cleaned DataFrame (nulls removed):")
df_cleaned.show()

spark.stop()