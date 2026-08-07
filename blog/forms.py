from django import forms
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
