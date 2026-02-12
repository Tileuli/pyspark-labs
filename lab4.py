from pyspark.sql import SparkSession
from pyspark.sql.functions import lit

spark = SparkSession.builder \
    .appName("Lab4") \
    .master("local[*]") \
    .getOrCreate()

data = [("Dmitry", 25, "HR"), ("Elena", 30, "IT"), ("Mikhail", 35, "Finance"), ("Olga", 28, "Marketing")]
df = spark.createDataFrame(data, ["Name", "Age", "Department"])

print("Original DataFrame:")
df.show()

df_with_constant = df.withColumn("Country", lit("Russia"))

print("Modified DataFrame with constant column:")
df_with_constant.show()

print("Original DataFrame again (unchanged):")
df.show()

spark.stop()