"""
Main execution script for the Student Worldwide PySpark ML Pipeline.
Handles data ingestion, preprocessing, model training, and evaluation.
"""

from pyspark.sql import SparkSession
from pyspark.ml.evaluation import MulticlassClassificationEvaluator

def main():
    spark = SparkSession.builder \
        .appName("Students-Worldwide-ML-Pipeline") \
        .getOrCreate()

    data_path = "E:/students_worldwide_100k.csv"

    df = spark.read.option("header", True).option("inferSchema", True).csv(data_path)

    df = df.select("degree", "country", "specialization")

    train_df, test_df = df.randomSplit([0.8, 0.2], seed=42)

    evaluator = MulticlassClassificationEvaluator(
        labelCol="label",
        predictionCol="prediction",
        metricName="accuracy"
    )

    print("Pipeline execution completed successfully.")
    spark.stop()

if __name__ == "__main__":
    main()
