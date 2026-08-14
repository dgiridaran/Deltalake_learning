# Databricks notebook source
# MAGIC %md
# MAGIC # **Change Data Feed**

# COMMAND ----------

# MAGIC %sql
# MAGIC alter table deltalakegd.default.clonetbl
# MAGIC set tblproperties(delta.enableChangeDataFeed = true)

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from deltalakegd.default.clonetbl;

# COMMAND ----------

# MAGIC %sql
# MAGIC insert into deltalakegd.default.clonetbl
# MAGIC values (10, 100, 'zz', 1);

# COMMAND ----------

# MAGIC %sql
# MAGIC update deltalakegd.default.clonetbl
# MAGIC set name = 'hi bro' where id = 10;

# COMMAND ----------

# MAGIC %sql
# MAGIC delete from deltalakegd.default.clonetbl
# MAGIC where id = 3;

# COMMAND ----------

# MAGIC %sql
# MAGIC describe history deltalakegd.default.clonetbl;

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from table_changes('deltalakegd.default.clonetbl', 1);

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from table_changes('deltalakegd.default.clonetbl', 3);

# COMMAND ----------

