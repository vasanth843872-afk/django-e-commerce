from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.core.validators import MinLengthValidator


class CustomUserCreationForm(UserCreationForm):
        username=forms.CharField(widget=forms.TextInput(attrs={'class':'form-control text-center','placeholder':'Enter Your Name','autocomplete':'off','width':'50px','style':'border:1px solid black','minlength':'7'}),validators=[MinLengthValidator(7)])
        password1=forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control text-center','id':'exampleInputPassword1','placeholder':' Password','style':'border:1px solid black'}))
        password2=forms.CharField(widget=forms.PasswordInput(attrs={
            'class':'form-control text-center','id':'exampleInputPassword2','placeholder':'Confirm password','style':'border:1px solid black'
        }))
        
        class Meta:
            model = User
            fields = ["username", "password1", "password2"]  
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
           