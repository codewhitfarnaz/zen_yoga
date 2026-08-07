from django import forms
from django.contrib.auth.models import User

from .models import Contact


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', ]

        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'نام شما'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'ایمیل شما'
            }),
            'phone': forms.TextInput(attrs={
                'placeholder':'شماره تلفن'

            }),}


class RegisterForm(forms.ModelForm):
    password=forms.CharField(widget=forms.PasswordInput,label='رمزعبور')
    password2=forms.CharField(widget=forms.PasswordInput,label='تکرار رمز عبور')
    class Meta:
        model = User
        fields = ['username', 'email', 'password']
    def clean(self):
        cleaned_date=super().clean()
        password=cleaned_date.get('password')
        password2=cleaned_date.get('password2')
        if password and password2 and password!=password2:
            raise
        forms.ValidationError('رمز های عبور یکسان نیستند')
        return cleaned_date
