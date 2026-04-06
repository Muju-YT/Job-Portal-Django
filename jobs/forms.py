from django import forms
from .models import Job

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ['title', 'description', 'requirements', 'salary_range', 'location', 'job_type', 'deadline']
        widgets = {
            'deadline': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            if field != 'job_type':
                self.fields[field].widget.attrs.update({'class': 'form-control bg-light'})
            else:
                self.fields[field].widget.attrs.update({'class': 'form-select bg-light'})
