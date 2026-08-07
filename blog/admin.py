from django.contrib import admin
from .models import Article,Trainer,Contact,Service


admin.site.register(Trainer)
admin.site.register(Service)

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name','email','phone',)
    search_fields = ('name','email','phone',)
    list_filter = ('created_at',)

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display=('id','title')