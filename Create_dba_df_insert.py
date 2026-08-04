# Databricks notebook source
# MAGIC %md
# MAGIC # Create Schema

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE SCHEMA IF NOT EXISTS ai_conference;
# MAGIC
# MAGIC -- Verify that the schema exists:
# MAGIC
# MAGIC SHOW SCHEMAS;

# COMMAND ----------

# MAGIC %md
# MAGIC # Create table

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE IF NOT EXISTS ai_conference.attendee_table (
# MAGIC     attendee_id INT,
# MAGIC     attendee_name STRING,
# MAGIC     age INT,
# MAGIC     company STRING
# MAGIC );

# COMMAND ----------

# MAGIC %md
# MAGIC # Populate table

# COMMAND ----------

# MAGIC %sql
# MAGIC INSERT INTO ai_conference.attendee_table
# MAGIC VALUES
# MAGIC     (1, 'Magda Bro', 67, 'SixSeven_AI')

# COMMAND ----------

# MAGIC %sql
# MAGIC INSERT INTO ai_conference.attendee_table
# MAGIC VALUES
# MAGIC     (2, 'Sarah Jones', 30, 'Microsoft'),
# MAGIC     (3, 'Mike Brown', 28, 'Google'),
# MAGIC     (4, 'Emma Wilson', 35, 'Google'),
# MAGIC     (5, 'Tom Davis', 21, 'Amazon'),
# MAGIC     (6, 'Lucy Clark', 58, 'Amazon'),
# MAGIC     (7, 'John Smith', 19, 'Microsoft');

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from ai_conference.attendee_table

# COMMAND ----------

# MAGIC %md
# MAGIC # verify:

# COMMAND ----------

spark.sql("""
SELECT *
FROM ai_conference.attendee_table
""").show()

# COMMAND ----------

# MAGIC %md
# MAGIC # create dataframe and data pipeline

# COMMAND ----------

dataframe = spark.sql("""
SELECT *
FROM ai_conference.attendee_table
""")

dataframe.collect()

# COMMAND ----------

# MAGIC %md
# MAGIC # aggregate min 
# MAGIC # and max age

# COMMAND ----------

aggregated_dataframe = spark.sql("""
SELECT company, 
Max(age) AS max_age,
min(age) AS min_age
FROM ai_conference.attendee_table
group by company
""")

aggregated_dataframe.collect()

# COMMAND ----------

# MAGIC %md
# MAGIC # create a new table with aggregation
# MAGIC # and insert data into a new table

# COMMAND ----------

create_table = spark.sql ("""
CREATE TABLE IF NOT EXISTS ai_conference.aggregate_company_age (
company varchar(32), 
max_age int, 
min_age int)
""")

spark.sql("""
INSERT INTO ai_conference.aggregate_company_age
SELECT company, 
Max(age) AS max_age,
min(age) AS min_age
FROM ai_conference.attendee_table
group by company
""")

# COMMAND ----------

dataframe_aggregate = spark.sql("""
SELECT *
FROM ai_conference.aggregate_company_age
""")
dataframe_aggregate.collect()