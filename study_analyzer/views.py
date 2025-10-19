# athena_project/study_analyzer/views.py

from django.shortcuts import render
from .models import AbuseLog  # 1. Correctly import the AbuseLog model
import pandas as pd
import numpy as np
import joblib
import os
import matplotlib.pyplot as plt
import io
import base64

# Build the path to the saved model file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'study_model.joblib')

# Load the trained model once when the server starts
model = joblib.load(MODEL_PATH)

# Function to convert marks to grade
def get_grade(marks):
    if marks < 24: return "F"
    elif marks >= 55: return "S"
    elif marks >= 50: return "A+"
    elif marks >= 45: return "A"
    elif marks >= 40: return "B+"
    elif marks >= 35: return "B"
    elif marks >= 30: return "C"
    elif marks >= 25: return "D"
    else: return "E"

# The main view for prediction
def predict_view(request):
    # This block handles form submissions (POST requests)
    # 2. All POST logic is now inside this single block
    if request.method == 'POST':
    
        # Add a log entry for every form submission.
        AbuseLog.objects.create(
            name=request.POST.get('name', 'N/A'),
            subject=request.POST.get('subject', 'N/A'),
            ip_address=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT', 'N/A'),
            reason="Form Submission Logged",
            request_path=request.path,
            form_data=str(request.POST)
        )

        # Get data from the form
        internal = float(request.POST.get('internal'))
        attendance = float(request.POST.get('attendance'))
        current_hours = float(request.POST.get('current_hours'))

        # --- Prediction Logic ---
        hours_range = np.arange(0, 4.1, 0.1)
        predicted_marks = []

        for h in hours_range:
            features_df = pd.DataFrame({
                "Internal_Marks_40": [internal],
                "Attendance_100": [attendance],
                "Allocated_Hrs": [h]
            })
            predicted_marks.append(model.predict(features_df)[0])

        predicted_marks = np.array(predicted_marks)

        current_df = pd.DataFrame({
            "Internal_Marks_40": [internal],
            "Attendance_100": [attendance],
            "Allocated_Hrs": [current_hours]
        })
        expected_current = model.predict(current_df)[0]

        best_hours = hours_range[np.argmax(predicted_marks)]
        best_marks = predicted_marks.max()

        # --- Plotting Logic ---
        plt.figure(figsize=(8, 6))
        plt.plot(hours_range, predicted_marks, label='Predicted Marks vs Hours')
        plt.scatter(current_hours, expected_current, color='red', label=f'Current Plan ({get_grade(expected_current)})', s=80)
        plt.scatter(best_hours, best_marks, color='green', label=f'Recommended Plan ({get_grade(best_marks)})', s=80)
        plt.axhline(24, color='orange', linestyle='--', label='Pass Mark (24)')
        plt.xlabel("Allocated Study Hours per Day")
        plt.ylabel("Predicted Semester Marks")
        plt.title("Study Plan Optimization")
        plt.legend()
        plt.grid(True)

        # Convert plot to an image string to display in HTML
        buffer = io.BytesIO()
        plt.savefig(buffer, format='png')
        buffer.seek(0)
        image_png = buffer.getvalue()
        buffer.close()
        plot_url = base64.b64encode(image_png).decode('utf-8')

        # Data to send to the results page
        context = {
            'expected_current': f"{expected_current:.2f}",
            'current_grade': get_grade(expected_current),
            'best_hours': f"{best_hours:.1f}",
            'best_marks': f"{best_marks:.2f}",
            'best_grade': get_grade(best_marks),
            'plot_url': plot_url
        }
        return render(request, 'study_analyzer/results.html', context)

    # This block handles the initial page load (GET request)
    return render(request, 'study_analyzer/predict_form.html')

def home_view(request):
    # This view just renders your beautiful homepage template.
    return render(request, 'study_analyzer/home.html')