from django.shortcuts import render
from django.http import HttpResponse

def category_list(request):
    return HttpResponse("List of all categories")

def category_detail(request, category_id):
    return HttpResponse(f"Details of category {category_id}")
