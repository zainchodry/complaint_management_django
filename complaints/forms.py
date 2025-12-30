from django import forms
from .models import Complaint


class ComplaintCreateForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = ['title', 'description']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter complaint title'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Describe your complaint',
                'rows': 5
            }),
        }


class ComplaintAdminUpdateForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = ['status', 'admin_review']
        widgets = {
            'status': forms.Select(attrs={
                'class': 'form-control'
            }),
            'admin_review': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Admin review or remarks',
                'rows': 4
            }),
        }
