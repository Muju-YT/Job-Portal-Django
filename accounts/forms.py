from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Profile
from companies.models import Company

class UserRegisterForm(UserCreationForm):
    ROLE_CHOICES = (
        ('job_seeker', 'Job Seeker'),
        ('employer', 'Employer (Recruiter)'),
    )
    role = forms.ChoiceField(choices=ROLE_CHOICES, widget=forms.Select(attrs={'class': 'form-select'}), required=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name']
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            if field != 'role':
                self.fields[field].widget.attrs.update({'class': 'form-control'})

    def save(self, commit=True):
        user = super().save(commit=False)
        role = self.cleaned_data.get('role')
        if role == 'employer':
            user.is_employer = True
        else:
            user.is_job_seeker = True
            
        if commit:
            user.save()
            if user.is_employer:
                Company.objects.create(user=user, name=f"{user.username}'s Company")
            if user.is_job_seeker:
                Profile.objects.create(user=user)
        return user

class JobSeekerProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['profile_picture', 'resume', 'bio']
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update({'class': 'form-control bg-light'})
