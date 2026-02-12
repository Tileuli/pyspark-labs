from pyspark.sql import SparkSession
import time

spark = SparkSession.builder \
    .appName("Lab10") \
    .master("local[*]") \
    .getOrCreate()

data = list(range(1, 1000001))

print("=" * 50)
print("PLAIN PYTHON APPROACH")
print("=" * 50)

start_time = time.time()
python_sum = sum(data)
python_time = time.time() - start_time
print(f"Sum: {python_sum}")
print(f"Execution time: {python_time:.4f} seconds")
print(f"Code complexity: 1 line (sum(data))")
print()

print("=" * 50)
print("SPARK APPROACH")
print("=" * 50)

start_time = time.time()
df = spark.createDataFrame([(x,) for x in data], ["number"])
spark_sum = df.selectExpr("sum(number)").collect()[0][0]
spark_time = time.time() - start_time
print(f"Sum: {spark_sum}")
print(f"Execution time: {spark_time:.4f} seconds")
print(f"Code complexity: 3+ lines (createDataFrame, selectExpr, collect)")
print()

print("=" * 50)
print("CONCLUSION")
print("=" * 50)
print(f"Python is {spark_time/python_time:.1f}x faster for this small task")
print("Spark overhead > benefit for small data")
print("Use Python for small datasets, simple operations")
print("Use Spark for BIG data (GBs/TBs), distributed processing")

spark.stop()