from django.urls import path
from . import views

urlpatterns = [
    path('hello/', views.hello),
    path('time/', views.time_api),
    path('upload-csv/' ,
views.upload_csv),
]