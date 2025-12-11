# train.py
import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import col
from pyspark.ml.recommendation import ALS
from pyspark.ml.evaluation import RegressionEvaluator
from pyspark.ml.tuning import CrossValidator, ParamGridBuilder
from utils import add_rating_column

DATA_DIR = os.path.join(os.path.dirname(__file__), '..', '..')
MODEL_DIR = os.path.join(os.path.dirname(__file__), 'models', 'als_model')

def create_spark_session():
    return SparkSession.builder \
        .appName("ReelsRecommender") \
        .config("spark.sql.adaptive.enabled", "true") \
        .config("spark.sql.adaptive.coalescePartitions.enabled", "true") \
        .config("spark.driver.host", "localhost") \
        .getOrCreate()

def load_data(spark):
    users_reels_path = os.path.join(DATA_DIR, 'user_reels.csv')
    reels_path = os.path.join(DATA_DIR, 'reels.csv')

    df = spark.read.csv(users_reels_path, header=True, inferSchema=True)
    reels = spark.read.csv(reels_path, header=True, inferSchema=True)
    return df, reels


def train_als(df):
    # Preprocess: add rating
    df = add_rating_column(df)

    # Cast userId and reelId to ints (ALS expects integer user/item ids)
    df = df.withColumn('userId', col('userId').cast('integer')) \
        .withColumn('reelId', col('reelId').cast('integer')) \
        .withColumn('rating', col('rating').cast('float'))

    train, test = df.randomSplit([0.8, 0.2], seed=42)

    als = ALS(
        userCol='userId',
        itemCol='reelId',
        ratingCol='rating',
        nonnegative=True,
        implicitPrefs=False,
        coldStartStrategy='drop'
    )

    # Optional: hyperparameter tuning (small grid)
    paramGrid = ParamGridBuilder() \
        .addGrid(als.rank, [8, 12]) \
        .addGrid(als.regParam, [0.05, 0.1]) \
        .addGrid(als.maxIter, [8, 12]) \
        .build()

    evaluator = RegressionEvaluator(metricName='rmse', labelCol='rating', predictionCol='prediction')

    cv = CrossValidator(estimator=als, estimatorParamMaps=paramGrid, evaluator=evaluator, numFolds=3)

    cvModel = cv.fit(train)
    bestModel = cvModel.bestModel

    # Evaluate
    predictions = bestModel.transform(test)
    rmse = evaluator.evaluate(predictions)
    print(f"Validation RMSE: {rmse}")

    # Save the best model
    if not os.path.exists(MODEL_DIR):
        os.makedirs(MODEL_DIR)

    bestModel.save(MODEL_DIR)
    print(f"Model saved to {MODEL_DIR}")

    return bestModel


if __name__ == '__main__':
    spark = create_spark_session()
    df, reels = load_data(spark)
    model = train_als(df)
    spark.stop()