from datetime import timedelta

from feast import Entity, FeatureView, Field, FileSource
from feast.types import Float64, Int64

# Entités : les clés qui identifient les lignes
user = Entity(name="user", join_keys=["user_id"])
movie = Entity(name="movie", join_keys=["movie_id"])

# Sources de données (chemins relatifs au dossier feature_repo)
user_source = FileSource(
    path="../data/features/user_features.parquet",
    timestamp_field="datetime",
)

movie_source = FileSource(
    path="../data/features/movie_features.parquet",
    timestamp_field="created_timestamp",
)

# Vue de features utilisateur
user_features_view = FeatureView(
    name="user_features",
    entities=[user],
    ttl=timedelta(days=36500),
    schema=[
        Field(name="n_ratings", dtype=Int64),
        Field(name="avg_rating", dtype=Float64),
        Field(name="std_rating", dtype=Float64),
        Field(name="min_rating", dtype=Int64),
        Field(name="max_rating", dtype=Int64),
        Field(name="n_unique_movies", dtype=Int64),
        Field(name="rating_range", dtype=Int64),
        Field(name="activity_span_days", dtype=Float64),
    ],
    source=user_source,
)

# Vue de features film
movie_features_view = FeatureView(
    name="movie_features",
    entities=[movie],
    ttl=timedelta(days=36500),
    schema=[
        Field(name="n_ratings", dtype=Int64),
        Field(name="avg_rating", dtype=Float64),
        Field(name="std_rating", dtype=Float64),
        Field(name="pct_high_rating", dtype=Float64),
        Field(name="pct_low_rating", dtype=Float64),
        Field(name="popularity_score", dtype=Float64),
    ],
    source=movie_source,
)
