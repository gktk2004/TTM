from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Task

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'email')

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'deadline', 'assigned_to']
        widgets = {
            'deadline': forms.DateInput(attrs={'type': 'date'}),
            'assigned_to': forms.CheckboxSelectMultiple(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['assigned_to'].queryset = User.objects.filter(role='MEMBER')

class TaskStatusForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['status']
