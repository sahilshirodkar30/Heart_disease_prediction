import joblib 
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier , GradientBoostingClassifier
from sklearn.svm import SVC
from sklearn.model_selection import cross_val_score

from data_preprocessing import preprocess_and_split

model_paths = 'models/model_new.pkl'

def get_models():
    return {
        "Logistic Regression": LogisticRegression(max_iter=1000),
        "Random Forest": RandomForestClassifier(
            n_estimators=300,
            max_depth=10,
            random_state=42
        ),
        "Support Vector Machine": SVC(kernel="rbf", probability=True),
        "Gradient Boosting": GradientBoostingClassifier()
    }

def train_models():
    X_train, X_test, y_train, y_test = preprocess_and_split()
    models = get_models()

    best_model = None
    best_score = 0
    best_model_name = None

    for name, model in models.items():
        scores = cross_val_score(model, X_train, y_train, cv=5,scoring='f1')

        mean_f1 = np.mean(scores)

        if mean_f1 > best_score:
            best_score = mean_f1
            best_model = model
            best_model_name = name

        print(f"{name}: {mean_f1}")

    best_model.fit(X_train, y_train)
    joblib.dump(best_model, model_paths)    

    return model_paths,X_test,y_test