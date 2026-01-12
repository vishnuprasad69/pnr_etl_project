import sys
from pathlib import Path

# Allow running this job script directly (python src/jobs/pnr_name_validation.py)
# by adding the project root to `sys.path` so imports like `src.*` work.
project_root = Path(__file__).resolve().parents[2]
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from pyspark.sql import functions as F
from src.utils.spark_session import get_spark_session

def run_pnr_validation():
    spark = get_spark_session("PNR_Validation_Job")
    
    # 1. Load Bronze Data
    # In production, these paths would be S3 buckets (s3://bucket/bronze/...)
    df_header = spark.read.option("header", "true").csv("data/raw/pnr_header.csv")
    df_pax = spark.read.option("header", "true").csv("data/raw/pax_name.csv")
    
    # 2. Define Join Keys (Primary Keys shared between Header and Pax)
    join_keys = ["extract_date", "pnr_record_locator", "pnr_creation_date", "envelope_number"]
    
    print("Step 1: Checking for Pax Records without matching Headers...")
    
    # 3. Perform Left Anti Join to find Orphans
    # "Give me all Pax rows where the Header doesn't exist"
    bad_pax_df = df_pax.join(df_header, on=join_keys, how="left_anti")
    
    bad_count = bad_pax_df.count()
    
    if bad_count > 0:
        print(f"FAILED: Found {bad_count} bad Pax records.")
        
        # 4. Format Bad Data for Logging (Matching your required format)
        log_output = bad_pax_df.withColumn(
            "BAD_RECORD_LOG",
            F.concat(
                F.lit("Bad Record (PAX_NAME): EXTRACT_DATE("), F.col("extract_date"),
                F.lit("), PNR_LOC("), F.col("pnr_record_locator"),
                F.lit("), ENVELOPE("), F.col("envelope_number"), F.lit(")")
            )
        )
        
        # Show some examples in the console
        log_output.select("BAD_RECORD_LOG").show(truncate=False)
        
        # Optional: Save bad records to a 'quarantine' folder for business review
        # log_output.write.mode("append").parquet("data/quarantine/bad_pax_records")
    else:
        print("SUCCESS: All Pax records have a valid Header.")

if __name__ == "__main__":
    run_pnr_validation()