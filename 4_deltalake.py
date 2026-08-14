# Databricks notebook source
# MAGIC %md
# MAGIC # **DML**

# COMMAND ----------

data = [(5, 100, 'aa', 1), (6, 200, 'bb', 2), (7, 300, 'cc', 3), (8, 400, 'dd', 4)]
df = spark.createDataFrame(data, ['id', 'salary', 'name', 'tip'])
display(df)

# COMMAND ----------

df.write.format("delta")\
    .mode("append")\
    .save("/Volumes/deltalakegd/default/deltavol/dmlsink/")

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from delta.`/Volumes/deltalakegd/default/deltavol/demosink/`;

# COMMAND ----------

# MAGIC %md
# MAGIC **update**

# COMMAND ----------

# MAGIC %sql
# MAGIC update delta.`/Volumes/deltalakegd/default/deltavol/dmlsink/`
# MAGIC set salary = 1000
# MAGIC where id = 5;

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from delta.`/Volumes/deltalakegd/default/deltavol/dmlsink`;

# COMMAND ----------

# MAGIC %md
# MAGIC so the update has done.
# MAGIC - it has create 2 extra parquet files.
# MAGIC - what happend is, it will create a new file with that updated value with the old value from the old file too.
# MAGIC - but with the deletion vector hiding the old value.
# MAGIC - the deletion vector will be in that deletion_.log file.
# MAGIC - the fourth file has the colease of all the data from all the file to improve the data processing efficiency.

# COMMAND ----------

# MAGIC %md
# MAGIC # **UPSERT**

# COMMAND ----------

data = [(5, 100, 'XYZ', 1), (6, 200, 'IKLO', 2), (9, 300, 'OPP', 3)]
df = spark.createDataFrame(data, ['id', 'salary', 'name', 'tip'])

# COMMAND ----------

from delta.tables import DeltaTable

# COMMAND ----------

dlt_obj = DeltaTable.forPath(spark, "/Volumes/deltalakegd/default/deltavol/dmlsink/")
dlt_obj.alias("trg").merge(df.alias("src"), "trg.id = src.id")\
        .whenMatchedUpdateAll()\
        .whenNotMatchedInsertAll()\
        .execute()


# COMMAND ----------

# MAGIC %sql
# MAGIC select * from delta.`/Volumes/deltalakegd/default/deltavol/dmlsink/`;

# COMMAND ----------

