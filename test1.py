import os
import sys

python_path = sys.executable

os.environ["PYSPARK_PYTHON"] = python_path
os.environ["PYSPARK_DRIVER_PYTHON"] = python_path

from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("MyFirstPySpark") \
    .master("local[1]") \
    .config("spark.pyspark.python", python_path) \
    .config("spark.driver.host", "127.0.0.1") \
    .config("spark.driver.bindAddress", "127.0.0.1") \
    .getOrCreate()

data = [
    (1, "Asha", 50000),
    (2, "Rahul", 60000),
    (3, "Priya", 45000)
]

df = spark.createDataFrame(
    data, ["id", "name", "salary"]
)

df.show()

spark.stop()
