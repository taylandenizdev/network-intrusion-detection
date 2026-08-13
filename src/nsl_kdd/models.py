from sklearn.base import clone
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer

def build_model_pipelines(preprocessor: ColumnTransformer) -> dict[str, Pipeline]:
    random_forest = RandomForestClassifier(n_estimators=200, class_weight="balanced", n_jobs=1, random_state=13)
    knn = KNeighborsClassifier(n_neighbors=5, weights="distance", n_jobs=1)

    random_forest_pipeline = Pipeline([
        ("preprocessor", clone(preprocessor)),
        ("model", random_forest)
    ])

    knn_pipeline = Pipeline([
        ("preprocessor", clone(preprocessor)),
        ("model", knn)
    ])

    return {
        "random_forest": random_forest_pipeline,
        "knn": knn_pipeline
    }