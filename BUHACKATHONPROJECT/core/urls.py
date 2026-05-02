from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path('map/', views.map_view, name='map_view'),
    path('posts/', views.forum_view, name='forum_view'),
    path('upvote/<int:post_id>/', views.upvote_post, name='upvote_post'),
    path('downvote/<int:post_id>/', views.downvote_post, name='downvote_post'),
]
