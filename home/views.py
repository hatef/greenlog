from django.shortcuts import render
from .models import Content
from django.http import HttpResponse
from django.core import serializers
# Create your views here.
def index(request):
    context = serializers.serialize('json',Content.objects.all())
    return HttpResponse(context)