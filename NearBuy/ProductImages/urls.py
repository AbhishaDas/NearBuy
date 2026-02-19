from django.urls import path
from . import views

urlpatterns = [
    path('<int:product_id>/', views.product_images, name='product-images'), 
    path('upload/<int:product_id>/', views.upload_image, name='upload_image'), 
]
