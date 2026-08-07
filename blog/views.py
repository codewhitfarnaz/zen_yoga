from django.shortcuts import render, redirect
from .models import Article, Trainer, Service
from .forms import ContactForm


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
            form.save()
            return redirect('contact_success')

    else:
        form = ContactForm()

    return render(request, 'contact.html', {'form': form})


def contact_success(request):
    return render(request, 'contact_success.html')



def service(request):
    return render(request, 'service.html')


def article_detail(request, id):
    article = Article.objects.get(id=id)
    return render(request, 'article_detail.html', {'article': article})

def services(request):
    services = Service.objects.all()
    return render(request, 'services.html',{'services': services})