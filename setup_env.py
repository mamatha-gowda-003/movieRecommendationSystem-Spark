import os
import sys

# Set environment variables for Spark on Windows
os.environ['PYSPARK_PYTHON'] = sys.executable
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable

print("Environment variables set for PySpark")
print(f"Using Python: {sys.executable}")