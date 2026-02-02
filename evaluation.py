import json
import joblib
from sklearn.metrics import f1_score

def eval(model_path,X_test,y_test):
    model = joblib.load(model_path)
    preds = model.predict(X_test)
    return f1_score(y_test,preds)

def load_refistry():
    with open('registry.json', 'r') as f:
        registry = json.load(f)
    return registry

def update_registry(model_path,f1):
    data = {
       "production_model": "models/model_new.pkl",
        "f1_score" : f1
    }
    with open('registry.json', 'w') as f:
        json.dump(data, f,indent=2)
    