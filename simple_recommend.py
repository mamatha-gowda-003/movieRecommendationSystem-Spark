import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import json
from collections import defaultdict

def load_data():
    """Load the CSV data"""
    users_reels = pd.read_csv('data/user_reels.csv')
    reels = pd.read_csv('data/reels.csv')
    return users_reels, reels

def create_user_item_matrix(users_reels):
    """Create a user-item matrix from the data"""
    # Create rating column similar to the Spark version
    users_reels['rating'] = np.minimum(
        (users_reels['watchTime']/10.0 + users_reels['liked']*1.5 + users_reels['shared']*1.0),
        5.0
    )
    
    # Pivot to create user-item matrix
    user_item_matrix = users_reels.pivot_table(
        index='userId', 
        columns='reelId', 
        values='rating', 
        fill_value=0
    )
    
    return user_item_matrix

def compute_item_similarity(user_item_matrix):
    """Compute item similarity matrix"""
    # Transpose to get item-user matrix
    item_user_matrix = user_item_matrix.T
    
    # Compute cosine similarity between items
    item_similarity = cosine_similarity(item_user_matrix)
    
    # Convert to DataFrame for easier handling
    item_similarity_df = pd.DataFrame(
        item_similarity,
        index=item_user_matrix.index,
        columns=item_user_matrix.index
    )
    
    return item_similarity_df

def get_recommendations(user_id, user_item_matrix, item_similarity_df, n=5):
    """Get recommendations for a specific user"""
    if user_id not in user_item_matrix.index:
        return []
    
    # Get user ratings
    user_ratings = user_item_matrix.loc[user_id]
    
    # Get items the user hasn't interacted with
    unrated_items = user_ratings[user_ratings == 0].index
    
    # Calculate predicted ratings for unrated items
    predictions = {}
    
    for item in unrated_items:
        # Find similar items that the user has rated
        similar_items = item_similarity_df[item].sort_values(ascending=False)[1:11]  # Top 10 similar items
        
        # Calculate weighted average rating
        weighted_sum = 0
        similarity_sum = 0
        
        for similar_item, similarity in similar_items.items():
            if user_ratings[similar_item] > 0:  # User has rated this similar item
                weighted_sum += similarity * user_ratings[similar_item]
                similarity_sum += abs(similarity)
        
        if similarity_sum > 0:
            predictions[item] = weighted_sum / similarity_sum
        else:
            predictions[item] = 0
    
    # Sort predictions and get top N
    sorted_predictions = sorted(predictions.items(), key=lambda x: x[1], reverse=True)[:n]
    
    return sorted_predictions

def main():
    print("Loading data...")
    users_reels, reels = load_data()
    
    print("Creating user-item matrix...")
    user_item_matrix = create_user_item_matrix(users_reels)
    
    print("Computing item similarities...")
    item_similarity_df = compute_item_similarity(user_item_matrix)
    
    print("Generating sample recommendations...")
    # Test with user ID 1
    recommendations = get_recommendations(1, user_item_matrix, item_similarity_df, 5)
    
    # Load reel metadata
    reel_dict = reels.set_index('reelId').to_dict('index')
    
    print("\nRecommendations for User 1:")
    print("-" * 40)
    for reel_id, score in recommendations:
        reel_info = reel_dict.get(reel_id, {})
        title = reel_info.get('title', 'Unknown')
        category = reel_info.get('category', 'Unknown')
        print(f"Reel ID: {reel_id}")
        print(f"  Title: {title}")
        print(f"  Category: {category}")
        print(f"  Predicted Score: {score:.2f}")
        print()

if __name__ == "__main__":
    main()