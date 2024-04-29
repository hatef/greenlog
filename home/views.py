from django.shortcuts import get_object_or_404, render, redirect
from .models import Content
from django.views import generic


class IndexView(generic.ListView):
    template_name = "home/index.html"
    context_object_name = "context"
    paginate_by = 2

    def get_queryset(self):
        return Content.objects.order_by("-created")[:5]


class DetailView(generic.DetailView):
    model = Content
    template_name = "home/get_content.html"


def create_content_view(request):
    return render(request, 'home/create_content.html')


def create_content(request):
    context = Content()
    context.title = request.POST['title']
    context.content = request.POST['content']
    context.save()
    return redirect("home:main")


def update_content_view(request, content_id):
    context = Content.objects.get(pk=content_id)
    return render(request, 'home/update_content.html', {"context": context})


def update_content(request, content_id):
    context = get_object_or_404(Content, pk=content_id)
    context.title = request.POST['title']
    context.content = request.POST['content']
    context.save()
    return redirect("home:detail", pk=context.id)


def get_content_by_tag(request, tag):
    context = Content.objects.filter(
        tags__tag=tag
    )
    return render(request, "home/get_content_by_tag.html", {"context": context})


def delete_content_by_id(request):
    content_id = request.POST["id"]
    content = Content.objects.get(pk=int(content_id))
    content.delete()
    return redirect("home:main")
