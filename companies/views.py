from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from jobs.forms import JobForm
from .forms import CompanyProfileForm
from jobs.models import Job
from applications.models import Application

@login_required
def employer_dashboard(request):
    if not getattr(request.user, 'is_employer', False):
        return redirect('home')
    try:
        company = request.user.company
        jobs = company.jobs.all().order_by('-created_at')
        active_jobs = jobs.count()
        # total_applications = sum(job.applications.count() for job in jobs)
        return render(request, 'companies/dashboard.html', {
            'jobs': jobs,
            'active_jobs': active_jobs
        })
    except Exception:
        return redirect('home')

@login_required
def post_job(request):
    if not getattr(request.user, 'is_employer', False):
        return redirect('home')
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.company = request.user.company
            job.save()
            messages.success(request, 'Job posted successfully!')
            return redirect('employer_dashboard')
    else:
        form = JobForm()
    return render(request, 'companies/post_job.html', {'form': form})

@login_required
def edit_company_profile(request):
    if not getattr(request.user, 'is_employer', False):
        return redirect('home')
    company = request.user.company
    if request.method == 'POST':
        form = CompanyProfileForm(request.POST, request.FILES, instance=company)
        if form.is_valid():
            form.save()
            messages.success(request, 'Company profile updated successfully!')
            return redirect('employer_dashboard')
    else:
        form = CompanyProfileForm(instance=company)
    return render(request, 'companies/edit_profile.html', {'form': form})

@login_required
def manage_job(request, job_id):
    if not getattr(request.user, 'is_employer', False):
        return redirect('home')
    job = get_object_or_404(Job, pk=job_id, company=request.user.company)
    applications = job.applications.all().order_by('-applied_at')
    return render(request, 'companies/manage_job.html', {'job': job, 'applications': applications})

@login_required
def update_application_status(request, app_id, status):
    if not getattr(request.user, 'is_employer', False):
        return redirect('home')
    application = get_object_or_404(Application, pk=app_id, job__company=request.user.company)
    valid_statuses = dict(Application.STATUS_CHOICES).keys()
    if status in valid_statuses:
        application.status = status
        application.save()
        messages.success(request, f'Status updated to {status}.')
    return redirect('manage_job', job_id=application.job.id)

@login_required
def edit_job(request, job_id):
    if not getattr(request.user, 'is_employer', False):
        return redirect('home')
    job = get_object_or_404(Job, pk=job_id, company=request.user.company)
    if request.method == 'POST':
        form = JobForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            messages.success(request, 'Job updated successfully!')
            return redirect('manage_job', job_id=job.id)
    else:
        form = JobForm(instance=job)
    return render(request, 'companies/post_job.html', {'form': form, 'is_edit': True})

@login_required
def delete_job(request, job_id):
    if not getattr(request.user, 'is_employer', False):
        return redirect('home')
    job = get_object_or_404(Job, pk=job_id, company=request.user.company)
    if request.method == 'POST':
        job.delete()
        messages.success(request, 'Job deleted successfully.')
        return redirect('employer_dashboard')
    return render(request, 'companies/delete_job.html', {'job': job})
