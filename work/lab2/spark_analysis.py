from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("DiabetesLab2").master("local[*]").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

df = spark.read.csv(
    "file:///workspaces/BIGDATALAB2/work/lab2/encounters.tsv",
    sep="\t",
    inferSchema=False,
).toDF("encounter_id", "patient_nbr", "age", "time_in_hospital", "readmitted", "medical_specialty")

df_typed = df.withColumn("time_in_hospital", F.col("time_in_hospital").cast("int"))

by_readmit = (
    df_typed.groupBy("readmitted")
    .agg(
        F.count("*").alias("encounters"),
        F.round(F.avg("time_in_hospital"), 4).alias("avg_days"),
    )
    .orderBy("readmitted")
)

by_age = (
    df_typed.groupBy("age")
    .agg(
        F.count("*").alias("encounters"),
        F.round(F.avg("time_in_hospital"), 4).alias("avg_days"),
        F.round(
            F.sum(F.when(F.col("readmitted") == "<30", 1).otherwise(0)) * 100.0 / F.count("*"),
            2,
        ).alias("readmit_lt30_pct"),
    )
    .orderBy("age")
)

out_path = "/workspaces/BIGDATALAB2/outputs/step5_pyspark.txt"
with open(out_path, "w", encoding="utf-8") as f:
    f.write("=== BY READMITTED ===\n")
    for r in by_readmit.collect():
        line = f"{r['readmitted']}\tencounters={r['encounters']}\tavg_days={r['avg_days']}"
        print(line)
        f.write(line + "\n")
    f.write("\n=== BY AGE ===\n")
    for r in by_age.collect():
        line = f"{r['age']}\tencounters={r['encounters']}\tavg_days={r['avg_days']}\tlt30_pct={r['readmit_lt30_pct']}%"
        print(line)
        f.write(line + "\n")

spark.stop()
