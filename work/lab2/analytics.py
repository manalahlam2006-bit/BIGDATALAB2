import sys
from pathlib import Path
from pyspark.sql import SparkSession, functions as F

spark = SparkSession.builder.appName("Lab02").master("local[2]").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")
try:
    schema = "eid STRING, patient STRING, age STRING, stay INT, readmitted STRING, specialty STRING"
    rows = spark.read.option("sep", "\t").schema(schema).csv(sys.argv[1])
    totals = rows.groupBy("readmitted").count().orderBy("readmitted")
    print("=== PHYSICAL PLAN (totals) ===")
    totals.explain()
    print("=== READMISSION TOTALS ===")
    totals.show(truncate=False)

    by_age = rows.groupBy("age").agg(
        F.count("*").alias("encounters"),
        F.round(F.avg("stay"), 4).alias("mean_stay"),
        F.sum(F.when(F.col("readmitted") == "<30", 1).otherwise(0)).alias("early"),
    )
    output = Path("lab2-age.parquet").resolve().as_uri()
    by_age.write.mode("overwrite").parquet(output)
    print("=== PARQUET READBACK BY AGE ===")
    spark.read.parquet(output).orderBy("age").show(truncate=False)
finally:
    spark.stop()
