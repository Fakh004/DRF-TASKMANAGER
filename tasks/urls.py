from django.urls import path
from .views import (
    tasks_api_view,
    task_detail_api_view,
    
)

urlpatterns = [
    path('tasks', tasks_api_view),
    path('edit/<int:pk>', task_detail_api_view)
    ]