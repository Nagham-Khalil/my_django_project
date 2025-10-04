from django import forms
from .models import post
class post_form(forms.ModelForm):
    name=forms.CharField(max_length=100)
    class Meta:
        model=post
        fields=['title','content']