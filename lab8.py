from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Lab8") \
    .master("local[*]") \
    .getOrCreate()

df = spark.read.csv("people.csv", header=True, inferSchema=True)

df.createOrReplaceTempView("people")

print("All people:")
spark.sql("SELECT * FROM people").show()

print("People older than 25:")
spark.sql("SELECT * FROM people WHERE age > 25").show()

print("People with missing age:")
spark.sql("SELECT * FROM people WHERE age IS NULL").show()

print("People with missing name:")
spark.sql("SELECT * FROM people WHERE name IS NULL").show()

print("Average age:")
spark.sql("SELECT AVG(age) as average_age FROM people").show()

print("Count by age:")
spark.sql("SELECT age, COUNT(*) as count FROM people GROUP BY age ORDER BY age").show()

spark.stop()