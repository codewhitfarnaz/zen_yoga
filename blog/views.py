from django.shortcuts import render, redirect, get_object_or_404
from django.shortcuts import render, redirect, get_object_or_404

from .forms import ContactForm, RegisterForm
from .models import Article
from .models import Trainer, Service, Class


def home(request):
    articles = Article.objects.all()
    return render(request, 'index.html', {'articles': articles})


def about(request):
    trainers = Trainer.objects.all()
    return render(request, 'about.html', {'trainers': trainers})


def contact_us(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)

        if form.is_valid():
            user = form.save()
            login = (request, user)
            return redirect('contact_success')

    else:
        form = RegisterForm()

    return render(request, 'contact.html', {'form': form})


def contact_success(request):
    return render(request, 'contact_success.html')


def service(request):
    return render(request, 'service.html')


def services(request):
    services = Service.objects.all()
    return render(request, 'service.html', {'services': services})


def classes(request):
    classes = Class.objects.all()
    return render(request, 'class.html')


def article_details(request, pk):
    article = get_object_or_404(Article, pk=pk)
    return render(request, 'single.html', {'article': article})


def articles(request):
    articles = Article.objects.all()
    return render(request, 'blog.html', {'articles': articles})


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
        return redirect('home')

    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})
