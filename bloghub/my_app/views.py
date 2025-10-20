from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from .models import Blog, Company
from .forms import InterestForm
from django.views.generic import ListView, DetailView
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

@login_required
def blog_index(request):
    blogs = Blog.objects.filter(user=request.user)
    return render(request, 'blogs/index.html', {'blogs': blogs})

def blog_detail(request, blog_id):
    blog = get_object_or_404(Blog, pk=blog_id)
    companys_blog_doesnt_have = Company.objects.exclude(
        id__in=blog.companys.values_list('id', flat=True)
    )

    if request.method == 'POST':
        interest_form = InterestForm(request.POST)
        if interest_form.is_valid():
            new_interest = interest_form.save(commit=False)
            new_interest.blog = blog
            new_interest.save()
            return redirect('blog-detail', blog_id=blog_id)
    else:
        interest_form = InterestForm()

    return render(request, 'blogs/detail.html', {
        'blog': blog,
        'interest_form': interest_form,
        'companys': companys_blog_doesnt_have,
    })

def associate_company(request, blog_id, company_id):
    Blog.objects.get(id=blog_id).companys.add(company_id)
    return redirect('blog-detail', blog_id=blog_id)

def remove_company(request, blog_id, company_id):
    blog = get_object_or_404(Blog, id=blog_id)
    if request.method == 'POST':
        blog.companys.remove(company_id)
    return redirect('blog-detail', blog_id=blog_id)

def add_interest(request, blog_id):
    form = InterestForm(request.POST)
    if form.is_valid():
        new_interest = form.save(commit=False)
        new_interest.blog_id = blog_id
        new_interest.save()
    return redirect('blog-detail', blog_id=blog_id)

def signup(request):
    error_message = ''
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('blog-index')
        else:
            error_message = 'Invalid sign up - try again'
    form = UserCreationForm()
    context = {'form': form, 'error_message': error_message}
    return render(request, 'signup.html', context)

class BlogCreate(LoginRequiredMixin, CreateView):
    model = Blog
    fields = ['name', 'description', 'city', 'state']

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class BlogUpdate(UpdateView):
    model = Blog
    fields = ['description', 'city', 'state']

class BlogDelete(DeleteView):
    model = Blog
    success_url = '/blogs/'

class CompanyCreate(CreateView):
    model = Company
    fields= '__all__'

class CompanyList(ListView):
    model = Company

class CompanyDetail(DetailView):
    model = Company

class CompanyUpdate(UpdateView):
    model = Company
    fields = ['name', 'position']

class CompanyDelete(DeleteView):
    model = Company
    fields = ['name', 'position']
    success_url = '/companys/'

class Home(LoginView):
    template_name = 'home.html'
