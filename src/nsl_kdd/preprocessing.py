from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder

import pandas as pd

def build_preprocessor(X: pd.DataFrame) -> ColumnTransformer:
    categorical_columns = X.select_dtypes(include=["object", "string"]).columns.tolist()

    numeric_columns = X.select_dtypes(include=["number"]).columns.tolist()

    numerical_pipeline = Pipeline([
        ("scaler", StandardScaler())
    ])

    categorical_pipeline = Pipeline([
        ("one_hot", OneHotEncoder(handle_unknown="ignore", sparse_output = True))
    ])

    preprocessor = ColumnTransformer([
        ("numeric", numerical_pipeline, numeric_columns),
        ("categoric", categorical_pipeline, categorical_columns)
    ])

    return preprocessor