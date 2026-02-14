from django.urls import path
from .views import (
    PostListView
)

urlpatterns = [
    path("List/", PostListView.as_view(), name='post_list'),
]