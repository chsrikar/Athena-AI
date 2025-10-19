# athena_project/study_analyzer/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # The empty string '' means this is the root URL for this app (i.e., /study/)
    # We are connecting it to the predict_view function from views.py
    path('', views.home_view, name='home_page'),

    path('form/', views.predict_view, name='predict_page'),
]