from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Lab9") \
    .master("local[*]") \
    .getOrCreate()

df = spark.read.csv("people.csv", header=True, inferSchema=True)

print("Step 1: Applying filter without action - no computation yet")
filtered_df = df.filter(df.age > 25)
print("Filter applied but nothing computed")

print("\nStep 2: Adding another transformation - still no computation")
selected_df = filtered_df.select("name", "age")
print("Select applied, still lazy")

print("\nStep 3: Triggering computation with show() action")
selected_df.show()

print("\nStep 4: Another action - count()")
count = selected_df.count()
print(f"Count: {count}")

print("\nStep 5: One more action - collect()")
data = selected_df.collect()
print(f"Collected data: {data}")

spark.stop()