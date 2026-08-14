# Databricks notebook source
# MAGIC %md
# MAGIC # **Optimize command**

# COMMAND ----------

df = spark.read.table("deltalakegd.default.clonetbl")

# COMMAND ----------

display(df)

# COMMAND ----------

df.write.format("delta") \
    .mode("append") \
    .save("/Volumes/deltalakegd/default/deltavol/optimization/")

# COMMAND ----------

# MAGIC %sql
# MAGIC optimize delta.`/Volumes/deltalakegd/default/deltavol/optimization/`;

# COMMAND ----------

# MAGIC %sql
# MAGIC describe history delta.`/Volumes/deltalakegd/default/deltavol/optimization/`;

# COMMAND ----------

# MAGIC %md
# MAGIC optimize command will collice all the small files into one file, for better performance.

# COMMAND ----------

# MAGIC %md
# MAGIC # **Z-Ordering**

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from delta.`/Volumes/deltalakegd/default/deltavol/optimization/`;

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from delta.`/Volumes/deltalakegd/default/deltavol/optimization/`
# MAGIC where id = 1;

# COMMAND ----------

# MAGIC %sql
# MAGIC optimize delta.`/Volumes/deltalakegd/default/deltavol/optimization/` zorder by (id);

# COMMAND ----------

# MAGIC %md
# MAGIC z-ordering will store the metadata of the key value we create on top of in the logfile so that when we query with that key it will skip the files and get the files with that exact value range of thet key.

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from delta.`/Volumes/deltalakegd/default/deltavol/optimization/`
# MAGIC where id = 1;

# COMMAND ----------

# MAGIC %md
# MAGIC # **LIQUID CLUSTERING**

# COMMAND ----------

# MAGIC %sql
# MAGIC alter table deltalakegd.default.clonetbl
# MAGIC cluster by (id);

# COMMAND ----------

