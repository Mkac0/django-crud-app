from django.urls import path
from . import views

urlpatterns = [
    path('', views.Home.as_view(), name='home'),
    path('about/', views.about, name='about'),
    path('accounts/signup/', views.signup, name='signup'),
    path('blogs/', views.blog_index, name='blog-index'),
    path('blogs/<int:blog_id>/', views.blog_detail, name='blog-detail'),
    path('blogs/create/', views.BlogCreate.as_view(), name='blog-create'),
    path('blogs/<int:pk>/update/', views.BlogUpdate.as_view(), name='blog-update'),
    path('blogs/<int:pk>/delete/', views.BlogDelete.as_view(), name='blog-delete'),
    path('blogs/<int:blog_id>/add-interest/', views.add_interest, name='add-interest'),
    path('blogs/create/company/', views.CompanyCreate.as_view(), name='company-create'),
    path(
        'blogs/<int:blog_id>/associate-company/<int:company_id>/', 
        views.associate_company, name='associate-company'
    ),
    path(
        'blogs/<int:blog_id>/remove-company/<int:company_id>/', 
        views.remove_company, name='remove-company'
    ),
    path('companys/<int:pk>/', views.CompanyDetail.as_view(), name='company-detail'),
    path('companys/', views.CompanyList.as_view(), name='company-index'),
    path('companys/<int:pk>/update/', views.CompanyUpdate.as_view(), name='company-update'),
    path('companys/<int:pk>/delete/', views.CompanyDelete.as_view(), name='company-delete'),
]
