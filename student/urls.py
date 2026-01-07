from django.urls import path
from .views import course_list_view, course_detail_view

urlpatterns = [
    path('courses/', course_list_view, name='course-list'),
    path('courses/<int:pk>/', course_detail_view, name='course-detail'),
]
