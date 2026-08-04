# Conference Attendee Aggregation - Step-by-Step Guide

This guide explains the correct order of execution for creating and populating the `company_aggregate` table from a conference attendee dataset.

## Overview

The goal is to:

1. Create a source table (`attendee_table`) containing conference attendee data.
2. Load sample data into the source table.
3. Create an aggregate table (`company_aggregate`).
4. Calculate the youngest and oldest attendee per company.
5. Insert the aggregated results into the target table.
6. Validate the results.

---

## Architecture

```text
attendee_table
      │
      │ Aggregate by company
      ▼
company_aggregate
 ├── company
 ├── max_age
 └── min_age
```

---

# Step 1: Create the Source Table

The aggregation depends on data from `ai_conference.attendee_table`.

```sql
CREATE TABLE IF NOT EXISTS ai_conference.attendee_table (
    attendee_id INT,
    attendee_name STRING,
    age INT,
    company STRING
);
```

---

# Step 2: Populate the Source Table with Sample Data

> Run this SQL script before running any Spark aggregation logic.

```sql
INSERT INTO ai_conference.attendee_table
VALUES
    (1, 'John Smith', 24, 'Microsoft'),
    (2, 'Sarah Jones', 30, 'Microsoft'),
    (3, 'Mike Brown', 28, 'Google'),
    (4, 'Emma Wilson', 35, 'Google'),
    (5, 'Tom Davis', 21, 'Amazon'),
    (6, 'Lucy Clark', 27, 'Amazon');
```

Verify the data:

```python
spark.sql("""
SELECT *
FROM ai_conference.attendee_table
""").show()
```

Expected output:

| attendee_id | attendee_name | age | company |
|------------|---------------|-----|----------|
| 1 | John Smith | 24 | Microsoft |
| 2 | Sarah Jones | 30 | Microsoft |
| 3 | Mike Brown | 28 | Google |
| 4 | Emma Wilson | 35 | Google |
| 5 | Tom Davis | 21 | Amazon |
| 6 | Lucy Clark | 27 | Amazon |

---

# Step 3: Remove Old Aggregate Table (Optional)

This ensures a clean start for each run.

```python
spark.sql("""
DROP TABLE IF EXISTS ai_conference.company_aggregate
""")
```

---

# Step 4: Create the Aggregate Table

Create the target table that will store company-level attendee statistics.

```python
spark.sql("""
CREATE TABLE IF NOT EXISTS ai_conference.company_aggregate (
    company VARCHAR(32),
    max_age INT,
    min_age INT
)
""")
```

---

# Step 5: Generate Aggregated Results

The following query calculates:

- Oldest attendee (`MAX(age)`)
- Youngest attendee (`MIN(age)`)

for each company represented at the conference.

```sql
SELECT
    company,
    MAX(age) AS max_age,
    MIN(age) AS min_age
FROM ai_conference.attendee_table
GROUP BY company;
```

Expected result:

| company | max_age | min_age |
|----------|----------|----------|
| Microsoft | 30 | 24 |
| Google | 35 | 28 |
| Amazon | 27 | 21 |

---

# Step 6: Insert Aggregated Data into Target Table

```python
spark.sql("""
INSERT INTO ai_conference.company_aggregate
SELECT
    company,
    MAX(age) AS max_age,
    MIN(age) AS min_age
FROM ai_conference.attendee_table
GROUP BY company
""")
```

---

# Step 7: Verify the Results

Query the aggregate table:

```python
dataframe = spark.sql("""
SELECT *
FROM ai_conference.company_aggregate
""")

dataframe.show()
```

Or:

```python
dataframe.collect()
```

Expected output:

| company | max_age | min_age |
|----------|----------|----------|
| Microsoft | 30 | 24 |
| Google | 35 | 28 |
| Amazon | 27 | 21 |

---

# Complete Spark Script

```python
# =====================================
# STEP 1: Create attendee source table
# =====================================

spark.sql("""
CREATE TABLE IF NOT EXISTS ai_conference.attendee_table (
    attendee_id INT,
    attendee_name STRING,
    age INT,
    company STRING
)
""")

# =====================================
# STEP 2: Populate sample attendee data
# Run once for testing
# =====================================

spark.sql("""
INSERT INTO ai_conference.
