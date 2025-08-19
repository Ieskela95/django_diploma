from django import forms

from django.contrib.auth.forms import AuthenticationForm,UserCreationForm,UserChangeForm

from users.models import User

class UserAuthorizationForm(AuthenticationForm):
    username = forms.CharField(widget= forms.TextInput(attrs={
    'placeholder':'Логин'}))
    password = forms.CharField(widget= forms.PasswordInput(attrs={
    'placeholder':'Пароль'}))

    class Meta:
        model = User
        fields =('username','password')

class UserRegistrationForm(UserCreationForm):
    name = forms.CharField(widget=forms.TextInput(attrs={
     'placeholder': 'Имя'}))
    surname = forms.CharField(widget=forms.TextInput(attrs={
    'placeholder': 'Фамилия'}))
    username = forms.CharField(widget=forms.TextInput(attrs={
    'placeholder': 'Логин'}))
    email = forms.CharField(widget=forms.EmailInput(attrs={
    'placeholder': 'Эл.почта'}))
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={
    'placeholder': 'Пароль'}))
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={
    'placeholder': 'Повторите пароль'}))
    
    class Meta:
        model = User
        fields =('name', 'surname', 'username', 'email', 'password1', 'password2')


class UserClientForm(UserChangeForm):
    name = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control py-4'}))
    surname = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control py-4'}))
    username = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control py-4', 'readonly': True}))
    email = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control py-4', 'readonly': True}))
    passport = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control py-4'}))
    num_telephone = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control py-4'}))

    class Meta:
        model = User
        fields = ('name', 'surname', 'username', 'email', 'passport', 'num_telephone')