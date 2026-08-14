# Databricks notebook source
# MAGIC %md
# MAGIC ## Create Delta Table
# MAGIC ### Using SQL API

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE deltalakegd.default.first_table
# MAGIC (
# MAGIC     id INT,
# MAGIC     salary Int
# MAGIC );

# COMMAND ----------

# MAGIC %md
# MAGIC ### Using Delta API

# COMMAND ----------

from delta.tables import DeltaTable, IdentityGenerator

# COMMAND ----------

DeltaTable.createIfNotExists(spark) \
    .tableName("deltalakegd.default.firstdeltaapi") \
    .addColumn("id", "INT") \
    .addColumn("salary", "INT") \
    .execute()


# COMMAND ----------

# MAGIC %sql
# MAGIC drop table deltalakegd.default.firstdeltaapi;

# COMMAND ----------

# MAGIC %md
# MAGIC # GENERATED COLUMNS

# COMMAND ----------

# MAGIC %md
# MAGIC ### identity columns

# COMMAND ----------

from pyspark.sql.types import *


# COMMAND ----------

DeltaTable.createIfNotExists(spark) \
    .tableName("deltalakegd.default.firstdeltaapi") \
    .addColumn("id_col", dataType=LongType() , generatedAlwaysAs=IdentityGenerator()) \
    .addColumn("salary", dataType = IntegerType()) \
    .addColumn("name", dataType = StringType()) \
    .execute()

# COMMAND ----------

# MAGIC %sql
# MAGIC INSERT INTO deltalakegd.default.firstdeltaapi
# MAGIC (salary, name)
# MAGIC values 
# MAGIC (100, 'aa'),
# MAGIC (200, 'bb');

# COMMAND ----------

# MAGIC %md
# MAGIC ### Computed columns

# COMMAND ----------

DeltaTable.createIfNotExists(spark) \
    .tableName("deltalakegd.default.seconddeltaapi") \
    .addColumn("id_col", dataType=LongType() , generatedAlwaysAs=IdentityGenerator())\
    .addColumn("salary", dataType = IntegerType())\
    .addColumn("name", dataType = StringType())\
    .addColumn("salaryAfterTax", dataType=LongType(), generatedAlwaysAs="CAST((salary * 0.7) as bigint)")\
    .execute()

# COMMAND ----------

# MAGIC %sql
# MAGIC INSERT INTO deltalakegd.default.seconddeltaapi
# MAGIC (salary, name)
# MAGIC values 
# MAGIC (100, 'aa'),
# MAGIC (200, 'bb');

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from deltalakegd.default.seconddeltaapi;

# COMMAND ----------

