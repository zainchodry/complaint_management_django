from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from . models import User


class RegisterForm(UserCreationForm):
    username = forms.CharField(max_length=150, required = True, widget=forms.TextInput(attrs={'class':'form-control'}))
    email = forms.EmailField(max_length=254, required = True, widget=forms.EmailInput(attrs={'class':'form-control'}))
    role = forms.ChoiceField(choices=User.Role_Choices, required = True, widget=forms.Select(attrs={'class':'form-control'}))
    password1 = forms.CharField(label='Password', widget=forms.PasswordInput(attrs={'class':'form-control'}))
    password2 = forms.CharField(label='Confirm Password', widget=forms.PasswordInput(attrs={'class':'form-control'}))

    class Meta:
        model = User
        fields = ('username', 'email', 'role', 'password1', 'password2')

    
class LoginForm(AuthenticationForm):
    username = forms.CharField(label = 'Email', widget = forms.EmailInput(attrs={'class':'form-control'}))
    password = forms.CharField(label = 'Password', widget = forms.PasswordInput(attrs={'class':'form-control'}))

    def clean(self):
        email = self.cleaned_data.get('username')
        password = self.cleaned_data.get('password')
        if email and password:
            try:
                user = User.objects.get(email=email)
                self.cleaned_data['username'] = user.username
            except User.DoesNotExist:
                raise forms.ValidationError("Invalid email or password.")
        return super().clean()
    
class ProfileEditForm(forms.ModelForm):
    username = forms.CharField(max_length=150, required = True, widget=forms.TextInput(attrs={'class':'form-control'}))
    email = forms.EmailField(max_length=254, required = True, widget=forms.EmailInput(attrs={'class':'form-control'}))
    role = forms.ChoiceField(choices=User.Role_Choices, required = True, widget=forms.Select(attrs={'class':'form-control'}))

    class Meta:
        model = User
        fields = ('username', 'email', 'role')

