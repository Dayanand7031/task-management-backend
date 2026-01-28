from django.urls import path, include
from . import views

urlpatterns = [
    path('api/auth/register/', views.register_user, name="register"),
    
    
     # TASK CRUD
    path('api/tasks/', views.TaskListCreateView.as_view(), name="task-list-create"),
    path('api/tasks/<int:pk>/', views.TaskDetailView.as_view(), name="task-detail"),
]