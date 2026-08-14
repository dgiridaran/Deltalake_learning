# Databricks notebook source
# MAGIC %md
# MAGIC # **UNIFORM**

# COMMAND ----------

# MAGIC %sql
# MAGIC create table deltalakegd.default.unitbl
# MAGIC using delta tblproperties(
# MAGIC   'delta.enableIcebergCompatV2' = 'true',
# MAGIC   'delta.universalFormat.enabledFormats' = 'iceberg');

# COMMAND ----------

