from django import forms
from django.forms import Textarea
from datetime import date
import re
from django.contrib.auth.models import User

class SignUpForm(forms.Form):
    username = forms.CharField(label='Логин', max_length=150)
    fullname = forms.CharField(label='ФИО', max_length=200)
    birthdate = forms.DateField(label='Дата рождения', widget=forms.DateInput(attrs={'type': 'date'}))
    phone = forms.CharField(label='Телефон', max_length=20)
    email = forms.EmailField(label='E-mail')
    pass1 = forms.CharField(label='Пароль', widget=forms.PasswordInput)
    pass2 = forms.CharField(label='Подтверждение пароля', widget=forms.PasswordInput)
    
    def clean_username(self):
        value = self.cleaned_data['username']
        if not re.match(r'^[a-zA-Z0-9]+$', value):
            raise forms.ValidationError('Только латинские буквы и цифры')
        if len(value) < 6:
            raise forms.ValidationError('Минимум 6 символов')
        from django.contrib.auth.models import User
        if User.objects.filter(username=value).exists():
            raise forms.ValidationError('Такой логин уже занят')
        return value
    
    def clean_pass1(self):
        value = self.cleaned_data['pass1']
        if len(value) < 8:
            raise forms.ValidationError('Минимум 8 символов')
        return value
    
    def clean(self):
        p1 = self.cleaned_data.get('pass1')
        p2 = self.cleaned_data.get('pass2')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError('Пароли не совпадают')

class ApplicationForm(forms.Form):
    vehicle_type = forms.ChoiceField(label='Вид транспорта', choices=[
        ('bus', 'Автобус'),
        ('ebus', 'Электробус'),
        ('tram', 'Трамвай'),
    ])
    start_date = forms.DateField(label='Дата начала', widget=forms.DateInput(attrs={'type': 'date'}))
    payment_type = forms.ChoiceField(label='Способ оплаты', choices=[
        ('cash', 'Наличные'),
        ('card', 'Безналичный'),
    ])
    
    def clean_start_date(self):
        value = self.cleaned_data['start_date']
        if value < date.today():
            raise forms.ValidationError('Дата не может быть в прошлом')
        return value

class ReviewForm(forms.Form):
    rating = forms.ChoiceField(label='Оценка', choices=[
        (1, '1 - Плохо'),
        (2, '2 - Удовлетворительно'),
        (3, '3 - Нормально'),
        (4, '4 - Хорошо'),
        (5, '5 - Отлично'),
    ])
    text = forms.CharField(label='Отзыв', max_length=500, widget=Textarea)


class SignUpForm(forms.Form):
    username = forms.CharField(label='Логин', max_length=150)
    fullname = forms.CharField(label='ФИО', max_length=200)
    birthdate = forms.DateField(label='Дата рождения', widget=forms.DateInput(attrs={'type': 'date'}))
    phone = forms.CharField(label='Телефон', max_length=20)
    email = forms.EmailField(label='E-mail')
    pass1 = forms.CharField(label='Пароль', widget=forms.PasswordInput)
    pass2 = forms.CharField(label='Подтверждение пароля', widget=forms.PasswordInput)
    
    def clean_username(self):
        value = self.cleaned_data['username']
        if not re.match(r'^[a-zA-Z0-9]+$', value):
            raise forms.ValidationError('Логин должен содержать только латинские буквы и цифры')
        if len(value) < 6:
            raise forms.ValidationError('Логин должен быть не менее 6 символов')
        if User.objects.filter(username=value).exists():
            raise forms.ValidationError('Пользователь с таким логином уже существует')
        return value
    
    def clean_pass1(self):
        value = self.cleaned_data['pass1']
        if len(value) < 8:
            raise forms.ValidationError('Пароль должен быть не менее 8 символов')
        return value
    
    def clean(self):
        p1 = self.cleaned_data.get('pass1')
        p2 = self.cleaned_data.get('pass2')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError('Пароли не совпадают')