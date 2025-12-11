# Reels Recommender (Spark + ALS)


## Setup
1. Clone the repo
2. Create a Python virtualenv (recommended)
python -m venv venv
source venv/bin/activate # on Windows: venv\Scripts\activate
3. Install requirements
pip install -r requirements.txt


## Data
Place `users_reels.csv` and `reels.csv` into the `data/` folder. Example files are included.


## Train
Run the training script:


python src/train.py


This will train (with small CV) and save the ALS model to `models/als_model`.


## Serve
Start the Flask API:


python src/recommend_api.py


Get recommendations with (example):


http://localhost:5000/recommend/1?n=5


## Notes
- For production, precompute top-K recommendations and store in a fast key-value store.
- Use implicit feedback ALS (implicitPrefs=True) if you treat watchTime as implicit signal.