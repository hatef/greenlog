from django.urls import path
from . import views

app_name = "home"
urlpatterns = [
    path("", views.index),
    path("content/new", views.create_content),
    path("content/<int:content_id>/view", views.get_content_by_id, name='detail'),
    path("content/<str:tag>/view", views.get_content_by_tag, name='tag'),
]