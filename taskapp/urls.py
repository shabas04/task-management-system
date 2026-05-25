from django.urls import path
from . import views

from django.contrib.auth import views as auth_views


urlpatterns = [

    # Home Page / Task List
    path('task_list', views.task_list, name='task_list'),

    # Register
    path(
        'register/',
        views.register_view,
        name='register'
    ),

    # Login
    path(
        '',
        auth_views.LoginView.as_view(
            template_name='login.html'
        ),
        name='login'
    ),

    # Logout
    path(
        'logout/',
        views.logout_view,
        name='logout'
    ),

    # Create Task
    path(
        'create/',
        views.task_create,
        name='task_create'
    ),

    # Task Detail
    path(
        'detail/<int:id>/',
        views.task_detail,
        name='task_detail'
    ),

    # Update Task
    path(
        'update/<int:id>/',
        views.task_update,
        name='task_update'
    ),

    # Delete Task
    path(
        'delete/<int:id>/',
        views.task_delete,
        name='task_delete'
    ),

    # Complete / Incomplete Toggle
    path(
        'toggle/<int:id>/',
        views.task_toggle,
        name='task_toggle'
    ),
]