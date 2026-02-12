from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Lab3") \
    .master("local[*]") \
    .getOrCreate()

data = [("Dmitry", 25, "HR"), ("Elena", 30, "IT"), ("Mikhail", 35, "Finance"), ("Olga", 28, "Marketing"), ("Alexey", 40, "IT"), ("Tatiana", 27, "HR")]
df = spark.createDataFrame(data, ["Name", "Age", "Department"])

print("Original DataFrame:")
df.show()

print("Filter using column expression (Age > 30):")
df.filter(df.Age > 30).show()

print("Filter using column expression (Department == 'IT'):")
df.filter(df.Department == "IT").show()

print("Filter using SQL-style string condition (Age <= 28):")
df.filter("Age <= 28").show()

print("Filter using SQL-style string condition (Department = 'HR'):")
df.filter("Department = 'HR'").show()

print("Filter with multiple conditions (Age > 25 AND Department = 'Marketing'):")
df.filter((df.Age > 25) & (df.Department == "Marketing")).show()

print("Filter with multiple conditions using SQL (Age > 25 AND Department = 'Marketing'):")
df.filter("Age > 25 AND Department = 'Marketing'").show()

spark.stop()