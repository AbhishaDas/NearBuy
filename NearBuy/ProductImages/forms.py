from django import forms
from .models import ProductImages

class ProductImageForm(forms.ModelForm):
    class Meta:
        model = ProductImages
        fields = ['image']
