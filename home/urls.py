from django.urls import path
from . import views

app_name = "home"
urlpatterns = [
    path("", views.IndexView.as_view(), name="main"),
    path("content/new",views.create_content, name="new"),
    path("content/new/form", views.create_content_view, name="new_form"),
    path("content/<int:content_id>/update", views.update_content, name="update"),
    path("content/<int:content_id>/update/form", views.update_content_view, name="update_form"),
    path("content/<int:pk>/view", views.DetailView.as_view(), name='detail'),
    path("content/<str:tag>/view", views.get_content_by_tag, name='tag'),
    path("content/delete", views.delete_content_by_id, name='delete'),
]