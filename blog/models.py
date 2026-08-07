from django.db import models


class Article(models.Model):
    title=models.CharField(max_length=20)
    image=models.ImageField(upload_to='articles/')
    content=models.TextField()
    created_at=models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title


class Trainer(models.Model):
    name=models.CharField(max_length=20)
    expert=models.CharField(max_length=20)
    image=models.ImageField(upload_to='trainers/')
    instagram=models.URLField(blank=True)

    def __str__(self):
        return self.name

class Contact(models.Model):
    name=models.CharField(max_length=20)
    email=models.EmailField()
    phone=models.CharField(max_length=20)
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name

class Service(models.Model):
    title=models.CharField(max_length=20,verbose_name='عنوان')
    description=models.TextField(max_length=100)
    icon=models.CharField(max_length=20,default='flaticon-workout',verbose_name='کلاس آیکون')

    def __str__(self):
        return self.title

class Class(models.Model):
    title=models.CharField(max_length=20,verbose_name='نام کلاس')
    trainer=models.ForeignKey(Trainer,on_delete=models.CASCADE)
    days=models.CharField(max_length=200,verbose_name='روزهای کلاسی')
    time=models.CharField(max_length=100,verbose_name='ساعت')
    image=models.ImageField(upload_to='classes/',verbose_name='تصویر کلاس')
    category=models.CharField(max_length=100,verbose_name='دسته بندی')


    def __str__(self):
        return self.title


