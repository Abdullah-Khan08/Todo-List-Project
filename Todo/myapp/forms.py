from django import forms
from .models import todo
import datetime

class TodoForm(forms.ModelForm):
    class Meta:
        model = todo
        fields = ['taskname', 'duedate', 'priority']
        widgets = {
            'taskname': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter task name'}),
            'duedate': forms.DateInput(
                attrs={
                    'type': 'date',
                    'min': datetime.date.today().strftime("%Y-%m-%d"),
                    'class': 'form-control'
                }
            ),
            'priority': forms.RadioSelect(
                attrs={'class': 'form-check-input'}
            )
        }
