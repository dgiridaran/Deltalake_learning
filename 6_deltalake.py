# Databricks notebook source
# MAGIC %md
# MAGIC # **TABLE UTILITY COMMANDS**

# COMMAND ----------

# MAGIC %sql
# MAGIC describe DETAIL deltalakegd.default.first_table;

# COMMAND ----------

# MAGIC %sql
# MAGIC describe extended deltalakegd.default.first_table;

# COMMAND ----------

# MAGIC %sql
# MAGIC describe history delta.`/Volumes/deltalakegd/default/deltavol/dmlsink/`;

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from delta.`/Volumes/deltalakegd/default/deltavol/dmlsink/`;

# COMMAND ----------

# MAGIC %md
# MAGIC # **TIME TRAVEL**

# COMMAND ----------

# MAGIC %sql
# MAGIC restore delta.`/Volumes/deltalakegd/default/deltavol/dmlsink/`
# MAGIC to version as of 3;

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from delta.`/Volumes/deltalakegd/default/deltavol/dmlsink/`;

# COMMAND ----------

# MAGIC %sql
# MAGIC describe history delta.`/Volumes/deltalakegd/default/deltavol/dmlsink/`;

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from delta.`/Volumes/deltalakegd/default/deltavol/dmlsink/`
# MAGIC version as of 5;

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from delta.`/Volumes/deltalakegd/default/deltavol/dmlsink/`
# MAGIC timestamp as of '2026-08-10T13:41:06.000+00:00';

# COMMAND ----------

# MAGIC %md
# MAGIC # **TABLE PROPERTY**

# COMMAND ----------

# MAGIC %sql
# MAGIC show tblproperties deltalakegd.default.firstdeltaapi;

# COMMAND ----------

# MAGIC %sql
# MAGIC show tblproperties delta.`/Volumes/deltalakegd/default/deltavol/dmlsink/`;

# COMMAND ----------

# MAGIC %md
# MAGIC # **VACUUM**

# COMMAND ----------

# MAGIC %sql
# MAGIC vacuum delta.`/Volumes/deltalakegd/default/deltavol/dmlsink/` retain 48 hours;

# COMMAND ----------

# MAGIC %md
# MAGIC This command will retain 2 days of history, where we can timetravel.

# COMMAND ----------

# MAGIC %md
# MAGIC # **CLONEING**

# COMMAND ----------

# MAGIC %sql
# MAGIC create table deltalakegd.default.clonetbl
# MAGIC clone delta.`/Volumes/deltalakegd/default/deltavol/dmlsink/` version as of 3;

# COMMAND ----------

# MAGIC %md
# MAGIC using this command we can clone the data from the perticulare version and load it in the table.
# MAGIC what we did here is known as deep cloneing.

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from deltalakegd.default.clonetbl;

# COMMAND ----------

# MAGIC %sql
# MAGIC create table deltalakegd.default.clonetblshallow
# MAGIC shallow clone deltalakegd.default.first_table;

# COMMAND ----------

# MAGIC %md
# MAGIC this is called as shallow clone its wont copy the data, it will just store the metadata and mapes the data part to the source table, shallow clone can only perfored on managed tables.

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from deltalakegd.default.clonetblshallow;

# COMMAND ----------

 