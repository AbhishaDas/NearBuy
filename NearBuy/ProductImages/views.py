from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from Product.models import Product
from .models import ProductImages

def product_images(request, product_id):
    return HttpResponse(f"Images for product {product_id}")


def upload_image(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST' and request.FILES.get('image'):
        ProductImages.objects.create(
            product=product,
            image=request.FILES['image']
        )
        return redirect('product_detail', id=product.id)

    return render(request, 'productimages/upload_image.html', {'product': product})

