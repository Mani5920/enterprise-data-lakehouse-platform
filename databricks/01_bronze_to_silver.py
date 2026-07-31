# Databricks notebook source
from pyspark.sql import functions as F
source = spark.read.option("header", True).csv("/mnt/bronze/sales")
clean = source.dropDuplicates(["sale_id"]).withColumn("ingested_at", F.current_timestamp())
clean.write.format("delta").mode("overwrite").save("/mnt/silver/sales")
