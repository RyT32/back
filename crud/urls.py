from django.urls import path
from . import views

app_name = "crud"
urlpatterns = [
    path('', views.posts, name='posts'),
    path('post_add',views.post_add,name='post_add'),
    path('post_post', views.post_post, name='post_post'),
    path('post_edit/<int:id>', views.post_edit, name='post_edit'),
    path('post_edit_post', views.post_edit_post, name='post_edit_post'),
    path('post_delete/<int:id>', views.post_delete, name='post_delete'),
]