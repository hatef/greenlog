from django.urls import path
from . import views
urlpatterns = [
    path("", views.index),
    path("new", views.create_content),
    path("view/<int:content_id>", views.get_content_by_id, name='detail'),
    path("view/<str:tag>", views.get_content_by_tag, name='tag'),
]