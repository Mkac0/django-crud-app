from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('blogs/', views.blog_index, name='blog-index'),
    path('blogs/<int:blog_id>/', views.blog_detail, name='blog-detail'),
    path('blogs/create/', views.BlogCreate.as_view(), name='blog-create'),
    path('blogs/<int:pk>/update/', views.BlogUpdate.as_view(), name='blog-update'),
    path('blogs/<int:pk>/delete/', views.BlogDelete.as_view(), name='blog-delete'),
]
