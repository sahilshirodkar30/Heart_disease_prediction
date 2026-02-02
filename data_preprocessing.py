import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
import joblib





def load_and_preprocess_data():
    df = pd.read_csv('heart_disease.csv')
    return df

def add_features(df):
    df['chol_age_ratio'] = df['chol'] / df['age'] # Cholesterol to age ratio
    df['hr_reserve'] = df['thalach'] - df['age'] # Heart rate reserve
    df['high_cholesterol'] = (df['chol'] > 240).astype(int) # High cholesterol indicator
    
    return df


def build_preprocessing(df):
    numerical_features = [
        "age", "trestbps", "chol", "thalach",
        "oldpeak", "ca",
        "chol_age_ratio", "hr_reserve"
    ]
    categorical_features = [
        "sex", "cp", "fbs", "restecg",
        "exang", "slope", "thal",
        "high_cholesterol"
    ]

    pipleline = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='mean')),
        ('scaler', StandardScaler())
    ])

    preprocessing = ColumnTransformer(
        transformers=[
            ('num', pipleline, numerical_features),
            ('cat', OneHotEncoder(), categorical_features)
        ]
    )

    return preprocessing

def preprocess_and_split():
    df = load_and_preprocess_data()

    df = add_features(df)

    X = df.drop('target', axis=1)
    y = df['target']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    preprocessing = build_preprocessing(df)

    X_train_pre = preprocessing.fit_transform(X_train)
    X_test_pre = preprocessing.transform(X_test)

    joblib.dump(preprocessing, 'preprocessing.joblib')


    return X_train_pre, X_test_pre, y_train, y_test

    

