# Databricks notebook source
# MAGIC %md
# MAGIC # **SCHEMA ENFORCEMENT**

# COMMAND ----------

data = [(1, 100, 'aa', 1), (2, 200, 'bb', 2), (3, 300, 'cc', 3), (4, 400, 'dd', 4)]
df = spark.createDataFrame(data, ['id', 'salary', 'name', 'sus_col'])
display(df)


# COMMAND ----------

df.write.format("delta")\
    .mode("append")\
    .save("/Volumes/deltalakegd/default/deltavol/demosink/")

# COMMAND ----------

# MAGIC %md
# MAGIC # **SCHEMA EVOLUTION**

# COMMAND ----------

df.write.format("delta")\
    .mode("append")\
    .option("mergeSchema", True)\
    .save("/Volumes/deltalakegd/default/deltavol/demosink/")

# COMMAND ----------

# MAGIC %md
# MAGIC # **READ DELTA DATA**

# COMMAND ----------

# MAGIC %md
# MAGIC # **TABLE**

# COMMAND ----------

# MAGIC %sql
# MAGIC  select * from deltalakegd.default.firstdeltaapi;

# COMMAND ----------

# MAGIC %md
# MAGIC # **DELTA LAKE**

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from delta.`/Volumes/deltalakegd/default/deltavol/demosink/`;

# COMMAND ----------

# MAGIC %md
# MAGIC # **OVER WRITE DATA**

# COMMAND ----------

data = [(1, 100, 'aa', 1), (2, 200, 'bb', 2), (3, 300, 'cc', 3), (4, 400, 'dd', 4)]
df = spark.createDataFrame(data, ['id', 'salary', 'name', 'tip'])
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC here you can see we need to overwrite schema also, because the new data has a new column name, with that we can't overwrite only data with overwriting schema.

# COMMAND ----------

df.write.format("delta")\
    .mode("overwrite")\
    .option("overwriteSchema", True)\
    .save("/Volumes/deltalakegd/default/deltavol/demosink/")

# COMMAND ----------

# MAGIC %md
# MAGIC the data is overwritten

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from delta.`/Volumes/deltalakegd/default/deltavol/demosink/`;

# COMMAND ----------

