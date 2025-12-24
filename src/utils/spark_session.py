from pyspark.sql import SparkSession

def get_spark_session(app_name="PNR_ETL_Project"):
    """Creates or retrieves a Spark Session."""
    return SparkSession.builder \
        .appName(app_name) \
        .config("spark.sql.sources.partitionOverwriteMode", "dynamic") \
        .getOrCreate()