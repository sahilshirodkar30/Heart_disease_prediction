from fastapi import FastAPI
import joblib
import json

app = FastAPI()

with open('registry.json') as f:
    registry = json.load(f)['production_model']

model = joblib.load(registry)

@app.get('/predict')
def predict(feature:list):
    pred = model.predict([feature])
    return pred[0]