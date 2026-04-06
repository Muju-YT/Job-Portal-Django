from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from .forms import UserRegisterForm, JobSeekerProfileForm

@login_required
def login_redirect(request):
    if getattr(request.user, 'is_employer', False):
        return redirect('employer_dashboard')
    elif getattr(request.user, 'is_job_seeker', False):
        return redirect('home')
    return redirect('home')

@login_required
def candidate_dashboard(request):
    if not getattr(request.user, 'is_job_seeker', False):
        return redirect('home')
    applications = request.user.applications.all().order_by('-applied_at')
    
    total_applied = applications.count()
    shortlisted = applications.filter(status='Shortlisted').count()
    rejected = applications.filter(status='Rejected').count()
    
    context = {
        'applications': applications,
        'total_applied': total_applied,
        'shortlisted': shortlisted,
        'rejected': rejected
    }
    return render(request, 'accounts/candidate_dashboard.html', context)

@login_required
def edit_profile(request):
    if not getattr(request.user, 'is_job_seeker', False):
        return redirect('home')
    profile = request.user.profile
    if request.method == 'POST':
        form = JobSeekerProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('candidate_dashboard')
    else:
        form = JobSeekerProfileForm(instance=profile)
    return render(request, 'accounts/edit_profile.html', {'form': form})

def register(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Account created for {user.username}!")
            return redirect('home')
    else:
        form = UserRegisterForm()
    return render(request, 'accounts/register.html', {'form': form})
