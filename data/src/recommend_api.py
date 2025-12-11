# recommend_api.py
import os
from flask import Flask, jsonify, request
from pyspark.sql import SparkSession
from pyspark.ml.recommendation import ALSModel
from pyspark.sql.functions import explode


MODEL_DIR = os.path.join(os.path.dirname(__file__), 'models', 'als_model')
DATA_DIR = os.path.join(os.path.dirname(__file__), '..', '..')


app = Flask(__name__)


# Create single SparkSession for the API
spark = SparkSession.builder \
    .appName("ReelsRecommenderAPI") \
    .config("spark.sql.adaptive.enabled", "true") \
    .config("spark.sql.adaptive.coalescePartitions.enabled", "true") \
    .config("spark.driver.host", "localhost") \
    .getOrCreate()


# Load metadata (reels) and model
reels_df = spark.read.csv(os.path.join(DATA_DIR, 'reels.csv'), header=True, inferSchema=True)
model = ALSModel.load(MODEL_DIR)


@app.route('/recommend/<int:user_id>', methods=['GET'])
def recommend_user(user_id):
    n = int(request.args.get('n', 5))

    # Use model to recommend N items for this single user
    users = spark.createDataFrame([(user_id,)], ["userId"]).selectExpr("userId")
    recs = model.recommendForUserSubset(users, n)

    if recs.count() == 0:
        return jsonify({"userId": user_id, "recommendations": []})

    rec = recs.collect()[0]['recommendations']

    # rec is a list of rows with (reelId, rating)
    recs_list = []
    for r in rec:
        reel_id = r['reelId']
        score = float(r['rating'])
        meta = reels_df.filter(reels_df.reelId == reel_id).collect()
        title = meta[0]['title'] if meta else None
        category = meta[0]['category'] if meta else None
        recs_list.append({"reelId": int(reel_id), "title": title, "category": category, "score": score})

    return jsonify({"userId": user_id, "recommendations": recs_list})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)