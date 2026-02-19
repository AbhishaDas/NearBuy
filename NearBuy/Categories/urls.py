from django.urls import path
from . import views

urlpatterns = [
    path('', views.category_list, name='category-list'),               # /categories/
    path('<int:category_id>/', views.category_detail, name='category-detail'),  # /categories/1/
]
