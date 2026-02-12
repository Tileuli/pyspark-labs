from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Lab2") \
    .master("local[*]") \
    .getOrCreate()

data = [("Dmitry", 25, "HR"), ("Elena", 30, "IT"), ("Mikhail", 35, "Finance"), ("Olga", 28, "Marketing")]
df = spark.createDataFrame(data, ["Name", "Age", "Department"])

total_rows = df.count()
print(f"Total rows: {total_rows}")

name_rows = df.select("Name").count()
print(f"Rows after selecting Name: {name_rows}")

age_rows = df.select("Age").count()
print(f"Rows after selecting Age: {age_rows}")

dept_rows = df.select("Department").count()
print(f"Rows after selecting Department: {dept_rows}")

spark.stop()