#predict.py
import os
import joblib
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier

#STEP1: Load the saved model (or train and save a dummy one if it doesn't exist)
def load_model(model_path="best-model.joblib"):
  if not os.path.exists(model_path):
    print(f"'{model_path}' not found. Training a quick fallback model...")
    data = load_breast_cancer()
    # Convert training data to a DataFrame so it contains feature names
    X = pd.DataFrame(data.data, columns=data.feature_names)
    y = data.target
    
    fallback_model = RandomForestClassifier(random_state=42)
    fallback_model.fit(X, y)
    joblib.dump(fallback_model, model_path)
    print(f"Fallback model trained and saved as '{model_path}'.")
  
  model = joblib.load(model_path)
  return model

#STEP2: create a reusable prediction function
def make_prediction(model, input_data):
  prediction = model.predict(input_data)
  # Use predict_proba to obtain actual probabilities
  probabilities = model.predict_proba(input_data)
  result = "Malignant" if prediction[0] == 0 else "Benign"
  return {
    "prediction": result,
    "probabilities": {
      "malignant": probabilities[0][0],
      "benign": probabilities[0][1]
    }
  }

#STEP3: run a sample prediction when executed directly
if __name__ == "__main__":
  # Delete old model file to regenerate it with feature names
  if os.path.exists("best-model.joblib"):
    os.remove("best-model.joblib")
    
  model = load_model()
  data = load_breast_cancer()
  feature_names = data.feature_names

  sample_input = dict(zip(feature_names, data.data[0]))

  # Modify a few values for demonstration
  sample_input["mean radius"] = 15.0
  sample_input["mean texture"] = 18.0
  sample_input["mean perimeter"] = 100.0

  input_df = pd.DataFrame(
    [sample_input],
    columns=feature_names
  )

  output = make_prediction(model, input_df)
  print("Model loaded successfully!")
  print("\nPrediction:", output["prediction"])
  print("\nPrediction Probabilities:")
  print("Malignant:", output["probabilities"]["malignant"])
  print("Benign:", output["probabilities"]["benign"])
