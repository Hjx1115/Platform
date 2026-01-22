from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('hello/', views.hello_world, name='hello'),
    path('post/<int:post_id>/', views.post_detail, name='post_detail'),
    # <int:post_id> 匹配数字，如 post/1/
]