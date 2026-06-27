import os
import joblib
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import (
    train_test_split,
    GridSearchCV
)
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# ==========================================================
# Load Dataset
# ==========================================================

df = pd.read_csv("data/environment_dataset.csv")

print("="*60)
print("Dataset Shape :", df.shape)
print("="*60)

# ==========================================================
# Features & Target
# ==========================================================

X = df.drop(columns=["risk"])

y = df["risk"]

categorical_features = ["city"]

numeric_features = [
    "feels_like",
    "humidity",
    "pressure",
    "wind_speed",
    "clouds",
    "visibility",
    "aqi",
    "hour",
    "month"
]

# ==========================================================
# Preprocessing
# ==========================================================

preprocessor = ColumnTransformer(
    transformers=[
        (
            "cat",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        ),
        (
            "num",
            "passthrough",
            numeric_features
        )
    ]
)

# ==========================================================
# Pipeline
# ==========================================================

pipeline = Pipeline([

    (
        "preprocessor",
        preprocessor
    ),

    (
        "classifier",
        RandomForestClassifier(
            random_state=42
        )
    )

])

# ==========================================================
# Hyperparameter Tuning
# ==========================================================

param_grid = {

    "classifier__n_estimators":[100,200,300],

    "classifier__max_depth":[10,20,None],

    "classifier__min_samples_split":[2,5]

}

grid = GridSearchCV(

    pipeline,

    param_grid,

    cv=5,

    scoring="accuracy",

    n_jobs=-1

)

# ==========================================================
# Train Test Split
# ==========================================================

X_train,X_test,y_train,y_test = train_test_split(

    X,

    y,

    test_size=0.20,

    random_state=42,

    stratify=y

)

# ==========================================================
# Train
# ==========================================================

print("\nTraining Model...\n")

grid.fit(

    X_train,

    y_train

)

print("\nTraining Completed!\n")

# ==========================================================
# Best Parameters
# ==========================================================

print("="*60)

print("Best Parameters")

print(grid.best_params_)

print("="*60)

best_model = grid.best_estimator_

# ==========================================================
# Prediction
# ==========================================================

pred = best_model.predict(X_test)

# ==========================================================
# Evaluation
# ==========================================================

accuracy = accuracy_score(

    y_test,

    pred

)

print(f"\nAccuracy : {accuracy:.4f}")

print("\nClassification Report\n")

print(

    classification_report(

        y_test,

        pred

    )

)

print("\nConfusion Matrix\n")

print(

    confusion_matrix(

        y_test,

        pred

    )

)

# ==========================================================
# Feature Importance
# ==========================================================

encoder = best_model.named_steps["preprocessor"]

city_features = encoder.named_transformers_["cat"].get_feature_names_out(["city"])

feature_names = list(city_features) + numeric_features

importance = best_model.named_steps["classifier"].feature_importances_

importance_df = pd.DataFrame({

    "Feature":feature_names,

    "Importance":importance

})

importance_df = importance_df.sort_values(

    by="Importance",

    ascending=False

)

print("\nTop Features\n")

print(

    importance_df.head(10)

)

# ==========================================================
# Plot Feature Importance
# ==========================================================

plt.figure(figsize=(10,6))

plt.barh(

    importance_df["Feature"][:10],

    importance_df["Importance"][:10]

)

plt.gca().invert_yaxis()

plt.title("Top 10 Feature Importance")

plt.tight_layout()

plt.show()

# ==========================================================
# Save Model
# ==========================================================

os.makedirs(

    "models",

    exist_ok=True

)

joblib.dump(

    best_model,

    "models/environment_risk_model.pkl"

)

print("\nModel Saved Successfully!")

print("\nLocation : models/environment_risk_model.pkl")