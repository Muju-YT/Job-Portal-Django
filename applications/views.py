from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from jobs.models import Job
from .models import Application

@login_required
def apply_job(request, job_id):
    if not getattr(request.user, 'is_job_seeker', False):
        messages.error(request, 'Only job seekers can apply for jobs.')
        return redirect('job_detail', pk=job_id)
        
    job = get_object_or_404(Job, pk=job_id)
    if Application.objects.filter(job=job, applicant=request.user).exists():
        messages.warning(request, 'You have already applied for this job.')
    else:
        Application.objects.create(job=job, applicant=request.user)
        messages.success(request, f'You have successfully applied for {job.title}!')
        
    return redirect('job_detail', pk=job.id)
