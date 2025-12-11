# utils.py
from pyspark.sql.functions import col, when


def add_rating_column(df):
    # watchTime -> base score, liked and shared boost, cap at 5.0
    return df.withColumn(
        "rating",
        when(
            (col("watchTime")/10.0 + col("liked")*1.5 + col("shared")*1.0) > 5.0,
            5.0
        ).otherwise(
            (col("watchTime")/10.0 + col("liked")*1.5 + col("shared")*1.0)
        )
    )