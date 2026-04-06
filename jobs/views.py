from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Job

@login_required
def home(request):
    jobs = Job.objects.all().order_by('-created_at')
    
    query = request.GET.get('q', '').strip()
    location = request.GET.get('location', '').strip()
    
    job_types = []
    if request.GET.get('type_ft') == 'on': job_types.append('Full-time')
    if request.GET.get('type_pt') == 'on': job_types.append('Part-time')
    if request.GET.get('type_ct') == 'on': job_types.append('Contract')
    if request.GET.get('type_in') == 'on': job_types.append('Internship')

    if query:
        jobs = jobs.filter(
            Q(title__icontains=query) | 
            Q(company__name__icontains=query) | 
            Q(description__icontains=query)
        ).distinct()
        
    if location:
        jobs = jobs.filter(location__icontains=location)
        
    if job_types:
        jobs = jobs.filter(job_type__in=job_types)
        
    paginator = Paginator(jobs, 9)
    page = request.GET.get('page')
    page_obj = paginator.get_page(page)
    
    return render(request, 'home.html', {'page_obj': page_obj})

@login_required
def job_list(request):
    return home(request)

@login_required
def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    has_applied = False
    if request.user.is_authenticated and getattr(request.user, 'is_job_seeker', False):
        has_applied = job.applications.filter(applicant=request.user).exists()
    return render(request, 'jobs/job_detail.html', {'job': job, 'has_applied': has_applied})
