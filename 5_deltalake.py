# Databricks notebook source
data = [(1, 100, 'xyz', 1), (9, 200, 'bb', 1), (10, 300, 'cc', 1)]
df = spark.createDataFrame(data, ['cust_id', 'salary', 'name', 'tip'])
display(df)

# COMMAND ----------

df.write.format("delta") \
        .mode("append")\
        .save("/Volumes/deltalakegd/default/deltavol/schemalevel/")

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Enable column mapping first
# MAGIC ALTER TABLE delta.`/Volumes/deltalakegd/default/deltavol/schemalevel/`
# MAGIC SET TBLPROPERTIES ('delta.columnMapping.mode' = 'name');
# MAGIC
# MAGIC -- Now rename the column
# MAGIC ALTER TABLE delta.`/Volumes/deltalakegd/default/deltavol/schemalevel/`
# MAGIC RENAME COLUMN name TO customer_name

# COMMAND ----------

# MAGIC %md
# MAGIC without setting the delta.coplumnMapping.mode = name we can't alter the column name in delta table.
# MAGIC
# MAGIC It will create a column mapping to the actual column in the .parquet file in the logfile, and it will update that mapping not the actual data itself.

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from delta.`/Volumes/deltalakegd/default/deltavol/schemalevel/`;

# COMMAND ----------

