import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib
import os

def train_and_save_model():
    # Get the directory of the current script
    app_dir = os.path.dirname(__file__)
    # Construct the full path to the CSV file
    csv_path = os.path.join(app_dir, 'Realistic_1Lakh_Students_HighMax.csv')
    # Construct the full path for the saved model
    model_path = os.path.join(app_dir, 'study_model.joblib')

    print(f"Loading dataset from: {csv_path}")
    df = pd.read_csv(csv_path)

    # Define features and target
    features = ["Internal_Marks_40", "Attendance_100", "Allocated_Hrs"]
    target = "Sem_Marks_60"

    # Prepare data, dropping rows with missing values
    df_cleaned = df.dropna(subset=features + [target])
    X_train = df_cleaned[features]
    y_train = df_cleaned[target]

    # Initialize and train the model
    model = LinearRegression()
    model.fit(X_train, y_train)

    print("✅ Model trained successfully!")

    # Save the trained model to a file
    joblib.dump(model, model_path)
    print(f"✅ Model saved to {model_path}")

# This allows the script to be run directly from the command line
if __name__ == '__main__':
    train_and_save_model()