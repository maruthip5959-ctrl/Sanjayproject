import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

def train_rf_model():
    # 1. Sample dataset representing physiological inputs and stress labels
    data = {
        'heart_rate': [72, 85, 98, 110, 75, 92, 105, 68, 88, 115],
        'temperature': [36.5, 36.8, 37.2, 38.0, 36.4, 37.0, 37.5, 36.2, 36.9, 38.2],
        'spo2': [98, 97, 95, 91, 99, 96, 93, 98, 97, 90],
        'stress_level': ['Normal', 'Medium', 'High', 'High', 'Normal', 'Medium', 'High', 'Normal', 'Medium', 'High']
    }

    df = pd.DataFrame(data)

    # 2. Define Features (X) and Target Label (y)
    X = df[['heart_rate', 'temperature', 'spo2']]
    y = df['stress_level']

    # 3. Split data into training and testing sets (80% train, 20% test)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 4. Initialize and train the Random Forest Classifier
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    # 5. Evaluate accuracy
    predictions = model.predict(X_test)
    acc = accuracy_score(y_test, predictions) * 100
    print(f"Random Forest Model Trained Successfully! Accuracy: {acc:.2f}%")
    
    return model

if __name__ == "__main__":
    train_rf_model()