from django.urls import path
from . import views

app_name = 'complaints'

urlpatterns = [
    path('create/', views.create_complaint, name='create_complaint'),
    path('my-complaints/', views.user_complaints, name='user_complaints'),
    path('admin/', views.admin_complaint_list, name='admin_complaint_list'),
    path('admin/<int:pk>/', views.admin_complaint_detail, name='admin_complaint_detail'),
]
