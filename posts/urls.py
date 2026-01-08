
from django.urls import path
from . import views

app_name = "posts" 

urlpatterns = [

    path("posts/", views.posts, name="posts"),
    path("posts/new/", views.posts_new, name="posts_new"),
    path("posts/<slug:slug>/", views.post_page, name="post_page"),

]