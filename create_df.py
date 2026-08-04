# dataframe = spark.sql("SELECT * FROM dataexpert_student.company_aggregate")
# dataframe = spark.sql("SELECT * FROM dataexpert_student.student_table")
spark.sql("drop table if exists dataexpert_student.company_aggregate")
 
create_table = spark.sql("create table if not exists dataexpert_student.company_aggregate (company varchar(32), max_age int, min_age int)")
#aggregate_dataframe = spark.sql("select company, max(age) as max_age, min(age) as min_age from dataexpert_student.student_table group by company")
 
spark.sql("insert into dataexpert_student.company_aggregate select company, max(age) as max_age, min(age) as min_age from dataexpert_student.student_table group by company")
 
dataframe.collect()
