from django import forms
from .models import ishchi

class ishchiForm(forms.ModelForm):
    class Meta:
        model = ishchi
        fields = ['name', 'email', 'cantact']