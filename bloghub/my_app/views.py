from django.shortcuts import render, get_object_or_404
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from .models import Blog

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def blog_index(request):
    blogs = Blog.objects.all()
    return render(request, 'blogs/index.html', {'blogs': blogs})

def blog_detail(request, blog_id):
    log = get_object_or_404(Blog, pk=blog_id)
    return render(request, 'blogs/detail.html', {'blog': blog})

class BlogCreate(CreateView):
    model = Blog
    fields = '__all__'

class BlogUpdate(UpdateView):
    model = Blog
    fields = ['description', 'city', 'state']

class BlogDelete(DeleteView):
    model = Blog
    success_url = '/blogs/'