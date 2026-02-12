from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Lab5") \
    .master("local[*]") \
    .getOrCreate()

data = [("Dmitry", 25, "HR"), ("Elena", 30, "IT"), ("Mikhail", 35, "Finance"), ("Olga", 28, "Marketing"), ("Alexey", 40, "IT"), ("Tatiana", 27, "HR")]
df = spark.createDataFrame(data, ["Name", "Age", "Department"])

print("Original DataFrame:")
df.show()

print("Group by Department and count:")
df.groupBy("Department").count().show()

print("Global average age:")
df.select("Age").groupBy().avg().show()

spark.stop()