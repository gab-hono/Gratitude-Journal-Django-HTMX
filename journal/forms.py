from django import forms
from .models import GratitudeEntry

class GratitudeEntryForm(forms.ModelForm):
    class Meta:
        model = GratitudeEntry
        fields = ['mood', 'content']
        widgets = {
            'mood': forms.Select(),
            'content': forms.Textarea(attrs={
                'placeholder': 'What are you grateful for today?',
                'rows': 3,
            }), 
        }