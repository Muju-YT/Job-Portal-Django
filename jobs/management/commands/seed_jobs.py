import random
from datetime import timedelta
from django.core.management.base import BaseCommand
from accounts.models import User
from companies.models import Company
from jobs.models import Job
from django.utils import timezone

class Command(BaseCommand):
    help = 'Seeds the database with 15 sample jobs'

    def handle(self, *args, **kwargs):
        # Create an employer user
        employer_user, created = User.objects.get_or_create(
            username='tech_employer',
            defaults={
                'email': 'contact@techemployer.com',
                'is_employer': True,
                'is_job_seeker': False
            }
        )
        if created:
            employer_user.set_password('password123')
            employer_user.save()

        # Create a company attached to this employer
        company, _ = Company.objects.get_or_create(
            user=employer_user,
            defaults={
                'name': 'Tech Innovators Inc.',
                'description': 'A leading technology company focused on cutting-edge software solutions.',
                'location': 'Bangalore',
                'website': 'https://techinnovators.test'
            }
        )

        job_data = [
            {"title": "Software Developer", "location": "Bangalore", "salary": "₹6 LPA", "type": "Full-time"},
            {"title": "Frontend Developer", "location": "Chennai", "salary": "₹5 LPA", "type": "Full-time"},
            {"title": "Backend Developer", "location": "Hyderabad", "salary": "₹7 LPA", "type": "Full-time"},
            {"title": "Data Analyst", "location": "Mumbai", "salary": "₹6.5 LPA", "type": "Full-time"},
            {"title": "Python Developer", "location": "Bangalore", "salary": "₹8 LPA", "type": "Full-time"},
            {"title": "UI/UX Designer", "location": "Pune", "salary": "₹5.5 LPA", "type": "Full-time"},
            {"title": "Full Stack Developer", "location": "Chennai", "salary": "₹9 LPA", "type": "Full-time"},
            {"title": "Machine Learning Engineer", "location": "Hyderabad", "salary": "₹10 LPA", "type": "Full-time"},
            {"title": "Web Developer", "location": "Coimbatore", "salary": "₹4.5 LPA", "type": "Part-time"},
            {"title": "DevOps Engineer", "location": "Bangalore", "salary": "₹11 LPA", "type": "Full-time"},
            {"title": "React JS Intern", "location": "Pune", "salary": "₹2 LPA", "type": "Internship"},
            {"title": "NodeJS Backend Intern", "location": "Chennai", "salary": "₹2 LPA", "type": "Internship"},
            {"title": "Senior Cloud Architect", "location": "Hyderabad", "salary": "₹25 LPA", "type": "Full-time"},
            {"title": "Freelance WordPress Dev", "location": "Remote", "salary": "₹4 LPA", "type": "Part-time"},
            {"title": "Data Science Intern", "location": "Bangalore", "salary": "₹3 LPA", "type": "Internship"},
        ]

        desc = "We are looking for a highly skilled professional to join our dynamic team.\n\nKey Responsibilities:\n- Build scalable software solutions.\n- Work across the full software development lifecycle.\n- Take ownership of complex projects and features."
        reqs = "1. Proven software development experience in relevant technologies.\n2. Strong analytical and problem-solving skills.\n3. Excellent communication and teamwork abilities.\n4. Relevant degree or equivalent experience."

        count = 0
        for data in job_data:
            job, created = Job.objects.get_or_create(
                title=data["title"],
                company=company,
                location=data["location"],
                salary_range=data["salary"],
                job_type=data["type"],
                defaults={
                    "description": desc,
                    "requirements": reqs,
                    "deadline": timezone.now() + timedelta(days=30),
                }
            )
            if created:
                count += 1

        self.stdout.write(self.style.SUCCESS(f'Successfully seeded {count} new jobs!'))
