import pandas as pd
from feast import FeatureStore

store = FeatureStore(repo_path="feature_repo")

# Couples utilisateur-film à interroger, à la date d'aujourd'hui
entity_df = pd.DataFrame(
    {
        "user_id": [1, 2, 3],
        "movie_id": [1, 2, 3],
        "event_timestamp": [pd.Timestamp.now(tz="UTC")] * 3,
    }
)

features = store.get_historical_features(
    entity_df=entity_df,
    features=[
        "user_features:n_ratings",
        "user_features:avg_rating",
        "movie_features:n_ratings",
        "movie_features:avg_rating",
        "movie_features:popularity_score",
    ],
    full_feature_names=True,
).to_df()

print(features)
