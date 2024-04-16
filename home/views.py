from django.shortcuts import get_object_or_404, render
from .models import Content


# Create your views here.
def index(request):
    context = Content.objects.all()
    return render(request, 'home/index.html', {'context': context})


def create_content(request):
    return render(request, 'home/create_content.html')


def get_content_by_id(request, content_id):
    context = get_object_or_404(Content, pk=content_id)
    return render(request, "home/get_content.html", {"context": context})


def get_content_by_tag(request, tag):
    context = Content.objects.filter(
        tags__tag=tag
    )
    return render(request, "home/get_content_by_tag.html", {"context": context})
