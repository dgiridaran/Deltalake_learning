# Databricks notebook source
# MAGIC %md
# MAGIC # **DELTA LOG**

# COMMAND ----------

data = [(1, 100, 'aa'), (2, 200, 'bb'), (3, 300, 'cc'), (4, 400, 'dd')]
df = spark.createDataFrame(data, ['id', 'salary', 'name'])
display(df)

# COMMAND ----------

df.write.format("delta")\
    .mode("append")\
    .save("/Volumes/deltalakegd/default/deltavol/demosink/")

# COMMAND ----------

# MAGIC %md
# MAGIC This .json file stores the metadata for the actual data in parquet file. and us it for reading and writing the correct file.

# COMMAND ----------

df = spark.read.format("json")\
        .load("/Volumes/deltalakegd/default/deltavol/demosink/_delta_log/00000000000000000000.json")

display(df)

# COMMAND ----------

