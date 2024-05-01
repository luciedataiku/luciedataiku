# -*- coding: utf-8 -*-
import dataiku
from dataiku import spark as dkuspark
from pyspark import SparkContext
from pyspark.sql import SQLContext

sc = SparkContext.getOrCreate()
sqlContext = SQLContext(sc)

# Read recipe inputs
web_last_year_sql = dataiku.Dataset("web_last_year_sql")
web_last_year_sql_df = dkuspark.get_dataframe(sqlContext, web_last_year_sql)

# Compute recipe outputs from inputs
# TODO: Replace this part by your actual code that computes the output, as a SparkSQL dataframe
test123_df = web_last_year_sql_df # For this sample code, simply copy input to output

# Write recipe outputs
test123 = dataiku.Dataset("test123")
dkuspark.write_with_schema(test123, test123_df)
