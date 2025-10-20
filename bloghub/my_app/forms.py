from django import forms
from .models import Interests

class InterestForm(forms.ModelForm):
    class Meta:
        model = Interests
        fields = ['hobby', 'work']
