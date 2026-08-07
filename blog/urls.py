from django.urls import path
from .views import home,about,contact_us,article_details,contact_success,service,classes,articles,register

urlpatterns=[
    path('',home,name='home'),
    path('about/', about ,name='about'),
    path('contact/',contact_us,name='contact'),
    path('contact/success/',contact_success,name='contact_us_success'),
    path('services/',service,name='services'),
    path('class/',classes,name='class'),
    path('article/<int:pk>/',article_details,name='article_detail'),
    path('articles/',articles,name='articles'),

    path('register/',register,name='register'),
]