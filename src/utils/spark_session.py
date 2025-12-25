import sys
import socketserver

# On Windows the `socketserver` module doesn't expose `UnixStreamServer`.
# PySpark expects this attribute; provide a lightweight substitute so imports
# don't fail when running on Windows. This is a compatibility shim only.
if sys.platform.startswith("win") and not hasattr(socketserver, "UnixStreamServer"):
    class UnixStreamServer(socketserver.TCPServer):
        pass

    socketserver.UnixStreamServer = UnixStreamServer
import platform
import sys

try:
    from pyspark.sql import SparkSession
except AttributeError as e:
    if platform.system() == "Windows" or "UnixStreamServer" in str(e):
        raise RuntimeError(
            "PySpark attempted to use Unix domain sockets which aren't available on Windows. "
            "Run this project on WSL (recommended), Linux, or macOS, or run it via a proper Spark installation using `spark-submit`."
        ) from e
    raise

def get_spark_session(app_name="PNR_ETL_Project"):
    """Creates or retrieves a local Spark Session."""
    spark = SparkSession.builder \
        .appName(app_name) \
        .master("local[*]") \
        .config("spark.sql.shuffle.partitions", "2") \
        .getOrCreate()
    
    return spark