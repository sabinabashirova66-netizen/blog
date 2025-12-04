from django.urls import path
from .views import (
    post_list,
    post_detail,
    create_post,
    edit_post,
    delete_post,
    posts_by_category,
    create_category,
    post_search,
    posts_by_tag,
)

urlpatterns = [
    path('', post_list, name='post_list'),
    path('post/<int:pk>/', post_detail, name='post_detail'),
    path('create/', create_post, name='create_post'),
    path('<int:pk>/edit/', edit_post, name='edit_post'),
    path('<int:pk>/delete/', delete_post, name='delete_post'),
    path('category/<int:pk>/', posts_by_category, name='posts_by_category'),
    path('categories/add/', create_category, name='create_category'),
    path('search/', post_search, name='post_search'),
    path('tag/<slug:tag_slug>/', posts_by_tag, name='posts_by_tag'),

]
