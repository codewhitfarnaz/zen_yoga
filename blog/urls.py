from django.urls import path
from .views import home,about,contact_us,article_detail,contact_success,service

urlpatterns=[
    path('',home,name='home'),
    path('about/', about ,name='about'),
    path('article/<int:id>/',article_detail,name='article_detail'),
    path('contact/',contact_us,name='contact'),
    path('contact/success/',contact_success,name='contact_us_success'),
    path('services/',service,name='services'),
]