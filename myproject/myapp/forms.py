from django import forms
from .models import emplyoeedetails

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = emplyoeedetails
        fields = '__all__'
