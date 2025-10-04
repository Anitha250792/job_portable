from django import forms
from django.contrib.auth.models import User
from .models import Resume, Job

class UserRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    user_type = forms.ChoiceField(choices=(('jobseeker','Job Seeker'),('employer','Employer')))

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'user_type']

class ResumeUploadForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = ['resume_file']

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ['title', 'description', 'location']
